"""Endpoint tests. Upstream APIs are stubbed in conftest."""

import re
from unittest.mock import patch

import pytest

from config import config


def test_homepage_renders(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Seasonal Horizon' in response.data
    assert b'{{' not in response.data, "unrendered Jinja placeholder"
    # The page takes its colours, and the home screen its icon, from the phase of the year.
    phase = re.search(rb'<html lang="en" data-phase="(darkening|returning_light|spring|summer|autumn)">',
                      response.data)
    assert phase
    assert b'icons/' + phase.group(1) + b'.png' in response.data


@pytest.mark.parametrize('phase', ['darkening', 'returning_light', 'spring', 'summer', 'autumn'])
def test_every_phase_has_an_icon(client, phase):
    """One for the home screen, and a drawn one beside the title."""
    assert client.get(f'/static/icons/{phase}.png').status_code == 200
    with patch('app.current_phase', return_value=phase):
        page = client.get('/')
    assert page.status_code == 200 and f'data-phase="{phase}"'.encode() in page.data


def test_the_service_worker_reaches_the_page(client):
    """Served from the root, or it could not open the page from its copy."""
    response = client.get('/sw.js')
    assert response.status_code == 200 and 'javascript' in response.content_type
    assert "register('/sw.js')" in client.get('/').get_data(as_text=True)


def test_health(client):
    assert client.get('/health').get_json() == {"status": "ok"}


# ===== Search =====

def test_search_returns_results(client):
    results = client.get('/api/search?q=Zurich').get_json()
    assert isinstance(results, list) and results
    assert results[0]['name'] == 'Zurich'
    # Montana is off the app's clock, so its sun times would be wrong.
    assert 'United States' not in [r['country'] for r in results]


def test_search_in_german_uses_swiss_spelling(client):
    names = [r['name'] for r in client.get('/api/search?q=Giessen&lang=de').get_json()]
    assert 'Giessen' in names and 'Gießen' not in names


@pytest.mark.parametrize('query', ['', 'B'])
def test_search_rejects_too_short_query(client, query):
    response = client.get(f'/api/search?q={query}')
    assert response.status_code == 200
    assert response.get_json() == []


def test_search_handles_special_characters(client):
    """Long enough to reach the API, so it must not blow up on the way."""
    response = client.get('/api/search?q=<script>')
    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


# ===== Uplift =====

def test_uplift_returns_text_and_well_formed_facts(client):
    data = client.get('/api/uplift').get_json()

    assert data['success']
    assert len(data['text']) > 50, "text should be a message, not a fragment"
    assert not re.search(r'\{\w+\}', data['text']), "raw placeholder leaked"

    facts = data['facts']
    assert re.fullmatch(r'\d+ h \d+ min|\d+ hours', facts['day_length'])
    assert re.fullmatch(r'\d{2}:\d{2}', facts['sunrise'])
    assert re.fullmatch(r'\d{2}:\d{2}', facts['sunset'])
    assert facts['gain_min'] is None or facts['gain_min'] >= 1
    # No sun line on the days the message itself tells of the sun.
    sun = facts['sun']
    assert sun is None or (sun['in_days'] in (0, 1) and isinstance(sun['hours'], int))
    assert facts['curve'] is None or len(facts['curve']['points']) > 30


def test_uplift_takes_the_forecast_the_browser_sends(client):
    from tests.conftest import _weather_payload
    sent = _weather_payload()
    sent['daily']['temperature_2m_max'] = [21] * 7

    # A message that says nothing of the sun, so the line under it always shows.
    with patch('services.uplift_engine._compose', return_value=('Lead.', 'Companion.', [])):
        data = client.post('/api/uplift', json={'forecast': sent, 'pollen': None}).get_json()
    assert data['success']
    assert data['facts']['sun']['temp_max'] == '21°C'
    for body in (None, {'forecast': None, 'pollen': None}, {'seen': 'x'}, {'seen': [[1], None]}, [1], 'x'):      # browser fetch failed, or junk
        assert client.post('/api/uplift', json=body).get_json()['success']


def test_uplift_takes_the_place_from_the_body(client):
    """In the URL it would end up in the access log; pages from before still send it there."""
    def day_length(**request):
        return client.post('/api/uplift', **request).get_json()['facts']['day_length']

    hamburg = day_length(json={'lat': 53.55, 'lon': 10.0})
    assert hamburg == day_length(query_string={'lat': 53.55, 'lon': 10.0}) != day_length(json={})
    for lat in ('x', None, [1]):
        assert client.post('/api/uplift', json={'lat': lat, 'lon': 8.54}).status_code == 400
    assert client.post('/api/uplift', json={'forecast': 'x' * 100_000}).status_code == 413


def test_an_open_page_can_tell_that_it_is_out_of_date(client):
    """The answer names the phase and version the page itself was made with."""
    data, page = client.get('/api/uplift').get_json(), client.get('/').get_data(as_text=True)
    assert f'data-phase="{data["phase"]}"' in page and f'data-version="{data["version"]}"' in page


@pytest.mark.parametrize('now,asked', [('2026-12-21T12:00', False), ('2027-02-10T12:00', True)])
def test_the_browser_asks_for_pollen_only_in_its_months(client, monkeypatch, now, asked):
    monkeypatch.setenv('SEASONAL_NOW', now)
    assert ('data-pollen-url="https://' in client.get('/').get_data(as_text=True)) is asked


@pytest.mark.parametrize('lang', ['en', 'de', 'xyz'])
def test_uplift_handles_every_language(client, lang):
    """Unknown languages fall back rather than failing."""
    data = client.get(f'/api/uplift?lat=47.37&lon=8.54&lang={lang}').get_json()
    assert data['success']
    assert data['text']


@pytest.mark.parametrize('lat,lon', [
    (89, 0),            # near the pole
    (-33.87, 151.21),   # far outside the region still answers
    (999, 8.54),        # out of range, gets clamped
])
def test_uplift_survives_awkward_coordinates(client, lat, lon):
    response = client.get(f'/api/uplift?lat={lat}&lon={lon}')
    assert response.status_code == 200


@pytest.mark.parametrize('lat', ['invalid', 'nan', 'inf'])
def test_uplift_rejects_coordinates_that_are_not_numbers(client, lat):
    assert client.get(f'/api/uplift?lat={lat}&lon=8.54').status_code == 400


# ===== Rate limiting =====

def test_rate_limit_allows_requests_under_the_limit(client):
    for _ in range(5):
        assert client.get('/api/uplift').status_code == 200


def test_rate_limit_blocks_once_the_limit_is_hit(client):
    for _ in range(config.RATE_LIMIT_UPLIFT):
        client.get('/api/uplift')

    response = client.get('/api/uplift')
    assert response.status_code == 429

    data = response.get_json()
    assert data['success'] is False
    assert 'rate limit' in data['error'].lower()
    assert 'retry_after' in data


def test_rate_limit_cannot_be_dodged_with_a_made_up_address(client):
    """X-Forwarded-For is the client's to fill; PythonAnywhere's X-Real-IP is not."""
    for i in range(config.RATE_LIMIT_UPLIFT):
        client.get('/api/uplift', headers={'X-Real-IP': '1.2.3.4', 'X-Forwarded-For': f'9.9.9.{i}'})

    blocked = client.get('/api/uplift', headers={'X-Real-IP': '1.2.3.4', 'X-Forwarded-For': '8.8.8.8'})
    assert blocked.status_code == 429
    assert client.get('/api/uplift', headers={'X-Real-IP': '5.6.7.8'}).status_code == 200
