import math
from urllib.parse import urlencode

from flask import Flask, render_template, request, jsonify

from config import config, today
from services.geocoding import search_cities
from services.logging_service import get_logger, log_event
from services.rate_limiter import rate_limit
from services.uplift_engine import POLLEN_BY_MONTH, current_phase, generate_uplift_data
from services.weather_service import FORECAST_QUERY, FORECAST_URL, POLLEN_QUERY, POLLEN_URL

app = Flask(__name__)
app.config['DEBUG'] = config.DEBUG
# The forecast and pollen a browser sends along are about 5 KB.
app.config['MAX_CONTENT_LENGTH'] = 100_000

logger = get_logger()
log_event('startup', f'debug={config.DEBUG}')

LANGUAGES = ('en', 'de')


def _lang():
    """The requested language, English if it is not one we have."""
    lang = request.args.get('lang', 'en')
    return lang if lang in LANGUAGES else 'en'


def _coordinate(sent, name, default, limit):
    """A coordinate from the body or the query, clamped to its range; None if it is not a number."""
    try:
        value = float(sent.get(name, request.args.get(name, default)))
    except (TypeError, ValueError):
        return None
    return max(-limit, min(limit, value)) if math.isfinite(value) else None


@app.route('/')
def index():
    # Defaults come from config so the client does not hardcode its own.
    return render_template(
        'index.html',
        version=config.VERSION,
        default_city=config.DEFAULT_CITY,
        default_lat=config.DEFAULT_LAT,
        default_lon=config.DEFAULT_LON,
        phase=current_phase(),
        # The browser asks Open-Meteo itself; the place is added there.
        forecast_url=f'{FORECAST_URL}?{urlencode(FORECAST_QUERY)}',
        # Empty in the months without pollen, which spares the browser a call.
        pollen_url=f'{POLLEN_URL}?{urlencode(POLLEN_QUERY)}' if today().month in POLLEN_BY_MONTH else '',
    )


@app.route('/sw.js')
def service_worker():
    # Not under /static/: a service worker only reaches pages below its own address.
    return app.send_static_file('sw.js')


@app.route('/api/search')
@rate_limit(config.RATE_LIMIT_SEARCH)
def search_city():
    try:
        return jsonify(search_cities(request.args.get('q', ''), _lang()))
    except Exception as e:
        log_event('error', f'search:{str(e)[:50]}')
        return jsonify([])


@app.route('/api/uplift', methods=['GET', 'POST'])
@rate_limit(config.RATE_LIMIT_UPLIFT)
def api_uplift():
    # A POST carries the place, and the forecast and pollen the browser fetched
    # itself. In the URL the place would end up in the server's access log.
    sent = request.get_json(silent=True)
    sent = sent if isinstance(sent, dict) else {}
    lat = _coordinate(sent, 'lat', config.DEFAULT_LAT, 90)
    lon = _coordinate(sent, 'lon', config.DEFAULT_LON, 180)
    if lat is None or lon is None:
        return jsonify({"success": False, "error": "Invalid coordinates"}), 400
    try:
        lang = _lang()
        # 0 is today's message; the "another" button counts up from there.
        variant = max(0, min(999, request.args.get('v', 0, type=int)))
        # What the browser's last message was about, so this one can differ.
        seen = sent.get('seen')
        seen = [topic for topic in seen if isinstance(topic, str)] if isinstance(seen, list) else []

        data = generate_uplift_data(lat, lon, lang=lang, variant=variant,
                                    forecast=sent.get('forecast'), pollen=sent.get('pollen'),
                                    seen=seen)
        # A page left open compares these with its own and reloads when they moved on.
        return jsonify({"success": True, "phase": current_phase(), "version": config.VERSION, **data})
    except Exception as e:
        log_event('error', f'uplift:{str(e)[:50]}')
        return jsonify({"success": False, "error": "Could not generate data"}), 500


@app.route('/health')
def health():
    """Simple health check endpoint."""
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    app.run(debug=True, port=8080)
