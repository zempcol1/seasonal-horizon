"""
Daylight, calculated rather than fetched.

Sunrise and sunset are astronomy, exact for any date, so there is no API to
wait for and no forecast window to run out of. That matters for milestones:
a sunset date weeks ahead is as certain as today's.
"""

from datetime import date, timedelta
from zoneinfo import ZoneInfo

from astral import Observer
from astral.sun import elevation, sun

from config import TIMEZONE

_TZ = ZoneInfo(TIMEZONE)

MILESTONE_HORIZON_DAYS = 5   # further off it would count down for weeks
HOUR_MARK_HORIZON_DAYS = 7
MIRROR_SEARCH_DAYS = 120     # how far back into autumn to look for a twin day
CURVE_LEAD_DAYS = 14         # the curve appears a fortnight before the solstice
CURVE_STEP_DAYS = 3


def _last_solstice(today):
    """
    The most recent solstice, June or December.

    Against December the change is a gain; against June it is a loss, which
    keeps "gained since the solstice" from turning true in November.
    """
    for candidate in (date(today.year, 12, 21), date(today.year, 6, 21)):
        if candidate <= today:
            return candidate
    return date(today.year - 1, 12, 21)


def _sun(observer, day):
    """Sunrise and sunset for one day, local time."""
    times = sun(observer, date=day, tzinfo=_TZ)
    return times["sunrise"], times["sunset"]


def _noon_height(observer, day):
    """How high the sun stands at midday, in degrees."""
    return elevation(observer, sun(observer, date=day, tzinfo=_TZ)["noon"])


def _clock_seconds(moment):
    return moment.hour * 3600 + moment.minute * 60 + moment.second


def _day_length(observer, day):
    sunrise, sunset = _sun(observer, day)
    return (sunset - sunrise).total_seconds()


def _next_sunrise_milestone(observer, today, today_sunrise):
    """
    When the sunrise next moves before a half-hour mark - 8:00, 7:30, ...

    Returns None while the mornings are still getting darker.
    """
    minutes = today_sunrise.hour * 60 + today_sunrise.minute
    target = (minutes // 30) * 30           # the :00 or :30 at or before today

    for offset in range(1, MILESTONE_HORIZON_DAYS + 1):
        sunrise, _ = _sun(observer, today + timedelta(days=offset))
        if sunrise.utcoffset() != today_sunrise.utcoffset():
            return None                     # summer time moves the clock, not the light
        if sunrise.hour * 60 + sunrise.minute < target:
            return {"time": f"{target // 60:02d}:{target % 60:02d}", "days": offset}
        if sunrise.hour * 60 + sunrise.minute > minutes:
            return None                     # heading the other way
    return None


def _hour_mark(observer, today, today_sec, yesterday_sec):
    """
    The day length crossing a whole hour: today, or within a week.

    {"hours": 10, "days": 0} means today is the first day over ten hours.
    """
    hours = int(today_sec // 3600)
    if yesterday_sec < hours * 3600 <= today_sec:
        return {"hours": hours, "days": 0}

    target = (hours + 1) * 3600
    for offset in range(1, HOUR_MARK_HORIZON_DAYS + 1):
        length = _day_length(observer, today + timedelta(days=offset))
        if length >= target:
            return {"hours": hours + 1, "days": offset}
        if length < today_sec:
            return None                     # the days are shrinking
    return None


def _autumn_twin(observer, today, today_sec, solstice):
    """
    The last day before the December solstice that was as long as today.

    "The light is back to where it was on 31 October" - a date people
    remember. Only looked for after a December solstice.
    """
    if solstice.month != 12:
        return None
    for back in range(1, MIRROR_SEARCH_DAYS + 1):
        day = solstice - timedelta(days=back)
        if _day_length(observer, day) >= today_sec:
            return day
    return None


def _next_sunset_milestone(observer, today, today_sunset):
    """
    When the sunset next crosses a half-hour mark - 17:00, 17:30, and so on.

    Returns None while the evenings are still drawing in.
    """
    minutes = today_sunset.hour * 60 + today_sunset.minute
    target = (minutes // 30 + 1) * 30       # next :00 or :30 after today

    for offset in range(1, MILESTONE_HORIZON_DAYS + 1):
        _, sunset = _sun(observer, today + timedelta(days=offset))
        if sunset.utcoffset() != today_sunset.utcoffset():
            return None                     # summer time moves the clock, not the light
        if sunset.hour * 60 + sunset.minute >= target:
            return {"time": f"{target // 60:02d}:{target % 60:02d}", "days": offset}
        if sunset.hour * 60 + sunset.minute < minutes:
            return None                     # heading the other way
    return None


def _earliest_sunset_gain(observer, today, today_sunset, solstice):
    """
    How much later the sun sets today than at its earliest, about ten days
    before the December solstice. Only asked for in the weeks after it,
    when the evenings are the first part of the day to grow back.
    """
    if solstice.month != 12 or (today - solstice).days > 31:
        return None
    earliest = min(_clock_seconds(_sun(observer, solstice - timedelta(days=back))[1])
                   for back in range(25))
    return _clock_seconds(today_sunset) - earliest


def light_curve(lat, lon, today):
    """
    The day length from 1 December to the March equinox, ready to draw: the
    flat bottom around the solstice, the climb after it, and today on it.

    Points are [x, y] from 0 to 1 - x through the span, y from the shortest
    day up to the equinox. None outside the span and before the last
    fortnight ahead of the solstice, when the line would only show descent.
    """
    year = today.year if today.month == 12 else today.year - 1
    start, turn, end = date(year, 12, 1), date(year, 12, 21), date(year + 1, 3, 20)
    if not turn - timedelta(days=CURVE_LEAD_DAYS) <= today <= end:
        return None

    observer = Observer(lat, lon)
    span = (end - start).days
    try:
        low, high = _day_length(observer, turn), _day_length(observer, end)

        def point(day):
            height = (_day_length(observer, day) - low) / (high - low)
            return [round((day - start).days / span, 3), round(max(0, height), 3)]

        days = [start + timedelta(days=n) for n in range(0, span, CURVE_STEP_DAYS)] + [end]
        return {
            "points": [point(day) for day in days],
            "today": point(today),
            "turn": point(turn),
            # Where the months begin, for the labels under the line. March
            # is left to the line's end, which is spring.
            "months": [[point(day)[0], day.month] for day in (
                start, date(year + 1, 1, 1), date(year + 1, 2, 1))],
            "days_to_turn": (turn - today).days,
        }
    except (ValueError, ZeroDivisionError):
        return None


def get_daylight_delta(lat, lon, today):
    """
    Day length, sunrise and sunset, and how the day has changed since
    yesterday, last week and the last solstice.

    Empty where the sun does not rise or set at all - polar day or night,
    far outside the region this app is made for.
    """
    observer = Observer(lat, lon)
    solstice = _last_solstice(today)
    try:
        times = sun(observer, date=today, tzinfo=_TZ)
        sunrise, sunset = times["sunrise"], times["sunset"]
        sunrise_before, sunset_before = _sun(observer, today - timedelta(days=1))
        today_sec = (sunset - sunrise).total_seconds()
        yesterday_sec = (sunset_before - sunrise_before).total_seconds()
        last_week_sec = _day_length(observer, today - timedelta(days=7))
        solstice_sec = _day_length(observer, solstice)
    except ValueError:
        return {}

    # Before the December solstice: how far the day still is from its
    # shortest. Close to zero, the year is standing almost still.
    above_shortest = None
    if solstice.month == 6:
        above_shortest = today_sec - _day_length(observer, date(today.year, 12, 21))

    return {
        "day_len_sec": today_sec,
        "above_shortest_sec": above_shortest,
        "delta_daily_sec": today_sec - yesterday_sec,
        "delta_weekly_sec": today_sec - last_week_sec,
        "delta_solstice_sec": today_sec - solstice_sec,
        "sunrise": sunrise,
        "sunset": sunset,
        "sunset_milestone": _next_sunset_milestone(observer, today, sunset),
        "sunrise_milestone": _next_sunrise_milestone(observer, today, sunrise),
        "hour_mark": _hour_mark(observer, today, today_sec, yesterday_sec),
        "autumn_twin": _autumn_twin(observer, today, today_sec, solstice),
        "sunset_later_sec": _earliest_sunset_gain(observer, today, sunset, solstice),
        # Civil dusk: still light enough to be outside without a lamp.
        "dusk": times["dusk"],
        # On the clock, against yesterday: negative means earlier. Sunsets
        # start getting later about ten days before the solstice, sunrises
        # earlier about ten days after it.
        "sunrise_shift_sec": _clock_seconds(sunrise) - _clock_seconds(sunrise_before),
        "sunset_shift_sec": _clock_seconds(sunset) - _clock_seconds(sunset_before),
        "noon_gain_deg": _noon_height(observer, today) - _noon_height(observer, solstice),
    }
