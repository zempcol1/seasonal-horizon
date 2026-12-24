"""Unit tests for the service modules."""

import re
from datetime import date, datetime, timedelta
from unittest.mock import patch

import pytest


class TestSolarService:

    def test_matches_the_published_times(self):
        """Zurich, 5 Oct 2026 - Open-Meteo gives 07:30 and 18:57."""
        from services.solar_service import get_daylight_delta

        r = get_daylight_delta(47.37, 8.54, date(2026, 10, 5))
        assert r["sunrise"].strftime("%H:%M") == "07:30"
        assert r["sunset"].strftime("%H:%M") == "18:57"

    def test_spring_gain_counts_all_the_way_from_december(self):
        """Fetching used to stop 92 days back, which undercounted from March."""
        from services.solar_service import get_daylight_delta

        r = get_daylight_delta(47.37, 8.54, date(2026, 5, 1))
        assert r["delta_solstice_sec"] > 6 * 3600

    def test_milestones_only_while_the_light_grows(self):
        from services.solar_service import get_daylight_delta

        january = get_daylight_delta(47.37, 8.54, date(2026, 1, 10))
        october = get_daylight_delta(47.37, 8.54, date(2026, 10, 5))
        assert january["sunset_milestone"] == {"time": "17:00", "days": 4}
        assert january["sunrise_milestone"] is None     # 08:00 is over a fortnight off
        later = get_daylight_delta(47.37, 8.54, date(2026, 1, 22))
        assert later["sunrise_milestone"] == {"time": "08:00", "days": 4}
        for key in ("sunset_milestone", "sunrise_milestone", "hour_mark", "autumn_twin"):
            assert october[key] is None, key

    def test_summer_time_is_not_more_light(self):
        """On 28 March 2027 the sunset jumps from 18:47 to 19:49, by the clock alone."""
        from services.solar_service import get_daylight_delta

        for day in range(22, 28):
            assert get_daylight_delta(47.37, 8.54, date(2027, 3, day))["sunset_milestone"] is None

    def test_evenings_turn_before_the_solstice_and_mornings_after(self):
        from services.solar_service import get_daylight_delta

        december = get_daylight_delta(47.37, 8.54, date(2025, 12, 14))
        assert december["delta_daily_sec"] < 0 < december["sunset_shift_sec"]
        assert get_daylight_delta(47.37, 8.54, date(2026, 1, 10))["sunrise_shift_sec"] < 0

    def test_december_is_within_minutes_of_the_shortest_day(self):
        from services.solar_service import get_daylight_delta

        early = get_daylight_delta(47.37, 8.54, date(2026, 12, 3))["above_shortest_sec"]
        assert 14 * 60 < early < 16 * 60
        assert get_daylight_delta(47.37, 8.54, date(2026, 1, 20))["above_shortest_sec"] is None

    def test_autumn_twin_is_as_long_as_today(self):
        """12 February has about the light of late October."""
        from services.solar_service import get_daylight_delta

        twin = get_daylight_delta(47.37, 8.54, date(2026, 2, 12))["autumn_twin"]
        assert date(2025, 10, 25) <= twin <= date(2025, 10, 31)

    def test_hour_mark_lands_on_the_crossing_day(self):
        from services.solar_service import get_daylight_delta

        ahead = get_daylight_delta(47.37, 8.54, date(2026, 1, 15))["hour_mark"]
        crossing = date(2026, 1, 15) + timedelta(days=ahead["days"])
        assert get_daylight_delta(47.37, 8.54, crossing)["hour_mark"] == \
            {"hours": ahead["hours"], "days": 0}

    def test_polar_night_yields_nothing(self):
        """No sunrise at all must mean no data, never a zero-filled result."""
        from services.solar_service import get_daylight_delta

        assert get_daylight_delta(89.0, 0.0, date(2026, 1, 10)) == {}


def _day(stamp, sunny, temp=5, weekday=0):
    return {"date": stamp, "weekday_index": weekday, "is_sunny": sunny,
            "sun_hours": 6 if sunny else 0, "temp_max": temp}


class TestWeatherService:

    def test_result_is_cached(self):
        from config import today
        from services import weather_service
        weather_service._cache.clear()

        with patch.object(weather_service, 'request_json') as mock_req:
            mock_req.return_value = {
                "daily": {
                    "time": [str(today()), str(today() + timedelta(days=1))],
                    "sunshine_duration": [20000, 0],
                    "daylight_duration": [30000, 30000],
                }
            }
            weather_service.fetch_daily_weather(47.37, 8.54)
            weather_service.fetch_daily_weather(47.37, 8.54)

        assert mock_req.call_count == 1

    def test_forecast_from_the_browser_spares_the_server_call(self):
        from tests.conftest import _weather_payload
        from services import weather_service

        with patch.object(weather_service, 'request_json') as mock_req:
            result = weather_service.fetch_daily_weather(47.37, 8.54, sent=_weather_payload())
            weather_service.fetch_daily_weather(47.37, 8.54, sent=_weather_payload())

        assert result["today"]["temp_max"] == 8
        assert mock_req.call_count == 0
        assert not weather_service._cache._entries      # one browser's data is not shared

    @pytest.mark.parametrize("sent", [
        [1, 2], {"daily": "x"}, {"daily": {"time": [5]}}, {"daily": {"time": ["not a date"]}},
        {"daily": {"time": ["2026-01-01"]}},                        # not today
    ])
    def test_unusable_forecast_from_the_browser_falls_back(self, sent):
        from services import weather_service
        result = weather_service.fetch_daily_weather(47.37, 8.54, sent=sent)
        assert result["today"]["temp_max"] == 8     # the server's own, from the stub

    def test_only_numbers_are_read_from_a_sent_forecast(self):
        from tests.conftest import _weather_payload
        from services import weather_service
        sent = _weather_payload()
        sent["elevation"] = "high"
        sent["daily"]["temperature_2m_max"][0] = "warm"
        sent["daily"]["sunshine_duration"][0] = float("inf")
        result = weather_service.fetch_daily_weather(47.37, 8.54, sent=sent)
        assert result["elevation"] is None
        assert result["today"]["temp_max"] is None
        assert result["today"]["sun_hours"] is None

    def test_pollen_from_the_browser_is_read_as_numbers(self):
        from services import weather_service
        sent = {"hourly": {"alder_pollen": [None, 12, 80.5, "lots"], "birch_pollen": "x"}}
        with patch.object(weather_service, 'request_json') as mock_req:
            assert weather_service.fetch_pollen(47.37, 8.54, sent=sent) == {"alder": 80.5}
        assert mock_req.call_count == 0

    @pytest.mark.parametrize("sent", [None, [1], {"hourly": [1]}, {"hourly": {"alder_pollen": ["x"]}}])
    def test_unusable_pollen_from_the_browser_falls_back(self, sent):
        from services import weather_service
        with patch.object(weather_service, 'request_json',
                          return_value={"hourly": {"grass_pollen": [3, 9]}}):
            assert weather_service.fetch_pollen(47.37, 8.54, sent=sent) == {"grass": 9}

    def test_sunshine_not_the_code_makes_a_sunny_day(self):
        """An "overcast" code with nine hours of sun is a sunny day."""
        from services.weather_service import _sun

        assert _sun(9 * 3600, 10 * 3600) == (9, True)
        assert _sun(1 * 3600, 10 * 3600) == (1, False)
        assert _sun(None, 10 * 3600) == (None, False)

    def test_analysis_finds_what_to_look_forward_to(self):
        from services.weather_service import _analyze_forecast

        grey_then_sun = [_day("", False), _day("", False), _day("", True)]
        assert _analyze_forecast(grey_then_sun)["next_sunny_in_days"] == 2

        # Thursday, sun all the way through the weekend.
        sunny_week = [_day("", True, weekday=d % 7) for d in range(3, 10)]
        analysis = _analyze_forecast(sunny_week)
        assert analysis["sunny_streak"] == 7
        assert analysis["next_sunny_in_days"] is None
        assert analysis["weekend_sunny"] is True

    def test_analysis_looks_back_a_month(self):
        from services.weather_service import _analyze_forecast

        history = [_day("2026-01-02", True, temp=12)] + \
            [_day(f"2026-01-{d:02d}", False, temp=3) for d in range(3, 20)]
        today = [_day("2026-01-20", True, temp=11)]
        analysis = _analyze_forecast(today, history)
        assert analysis["grey_days_before"] == 17
        assert analysis["warmest_since"] == "2026-01-02"
        assert _analyze_forecast([_day("", True, temp=20)], history)["warmest_since"] == ""

    def test_first_frost_needs_a_frost_free_month_behind_it(self):
        from services.weather_service import _analyze_forecast

        mild = [{**_day(f"d{i}", False), "temp_min": 4} for i in range(30)]
        frosty = [{**_day("", False), "temp_min": -1, "code": 73}]
        analysis = _analyze_forecast(frosty, mild)
        assert analysis["first_frost"] and analysis["first_snow"]

        mild[10]["temp_min"] = -2
        assert not _analyze_forecast(frosty, mild)["first_frost"]
        assert not _analyze_forecast(frosty, mild[:5])["first_snow"]    # too little history

    def test_low_cloud_lid(self):
        """Hochnebel: low cloud thick, nothing above - measured from the layers."""
        from services.weather_service import _low_cloud_lid

        times = [f"2026-01-20T{h:02d}:00" for h in range(24)]
        lid = {"time": times, "cloud_cover_low": [95] * 24,
               "cloud_cover_mid": [5] * 24, "cloud_cover_high": [10] * 24}
        overcast = {**lid, "cloud_cover_mid": [90] * 24}
        assert _low_cloud_lid(lid, "2026-01-20") is True
        assert _low_cloud_lid(overcast, "2026-01-20") is False
        assert _low_cloud_lid({}, "2026-01-20") is False

    def test_the_hours_that_hold_the_sun(self):
        from services.weather_service import _sun_window

        def window(sun, hours=24):
            """`sun` in minutes by the hour it shines in; Open-Meteo stamps it an hour later."""
            return _sun_window({"time": [f"2026-01-20T{h:02d}:00" for h in range(hours)],
                                "sunshine_duration": [sun.get(h - 1, 0) * 60 for h in range(hours)]},
                               "2026-01-20")

        assert window({12: 40, 13: 50}) == (12, 14)
        assert window({10: 5, 12: 40, 13: 50}) == (12, 14)
        assert window({10: 30, 12: 40, 13: 50}) is None     # spread over the day
        assert window({12: 20, 13: 20}) is None             # too little to go out for
        assert window({12: 40, 13: 50}, hours=16) is None   # the afternoon is not known yet
        assert _sun_window({}, "2026-01-20") is None

    @pytest.mark.parametrize('temps,expected', [
        ([10, 11, 12, 15, 16, 17, 18], ("warming", "warming_strong")),
        ([18, 17, 16, 12, 11, 10, 9], ("stable",)),     # cooling is not a signal
        ([15, 15, 15, 15, 15, 15, 15], ("stable",)),
    ])
    def test_temperature_trend(self, temps, expected):
        from services.weather_service import _temp_trend

        assert _temp_trend(temps)[0] in expected


class TestRateLimiter:

    def test_allows_under_limit_then_blocks(self):
        from services.rate_limiter import RateLimiter

        limiter = RateLimiter()
        for _ in range(5):
            assert limiter.is_allowed("1.2.3.4", 5) is True
        assert limiter.is_allowed("1.2.3.4", 5) is False

    def test_limits_are_per_ip(self):
        from services.rate_limiter import RateLimiter

        limiter = RateLimiter()
        for _ in range(5):
            limiter.is_allowed("ip1", 5)
        assert limiter.is_allowed("ip2", 5) is True


class TestApiClient:

    def test_a_failed_service_is_left_alone_for_a_minute(self):
        import requests
        from services import api_client

        with patch.dict(api_client._down_until, clear=True), \
             patch.object(api_client.time, 'sleep'), \
             patch('requests.get', side_effect=requests.exceptions.Timeout) as mock_get:
            assert api_client.request_json("https://down.example", {}) is None
            assert api_client.request_json("https://down.example", {}) is None
            assert mock_get.call_count == api_client.config.API_MAX_RETRIES

            api_client.request_json("https://other.example", {})    # other hosts still tried
            assert mock_get.call_count == 2 * api_client.config.API_MAX_RETRIES

    def test_daily_budget_stops_upstream_calls(self):
        """Past the budget the app stops asking, so nobody can spend the quota alone."""
        from services import api_client

        with patch.object(api_client, 'UPSTREAM_DAILY_LIMIT', 2), \
             patch.dict(api_client._budget, {"day": None, "used": 0}), \
             patch('requests.get') as mock_get:
            mock_get.return_value.json.return_value = {"ok": True}
            results = [api_client.request_json("https://example.org", {}) for _ in range(3)]

        assert results == [{"ok": True}, {"ok": True}, None]
        assert mock_get.call_count == 2

    def test_cache_drops_the_oldest_when_full(self):
        """Many different coordinates must not grow the cache without end."""
        from services.api_client import TTLCache

        cache = TTLCache(60, max_size=2)
        for key in ("a", "b", "c"):
            cache.set(key, key.upper())
        assert cache.get("a") is None
        assert (cache.get("b"), cache.get("c")) == ("B", "C")


JANUARY = date(2026, 1, 20)

SOLAR = {
    "day_len_sec": 32640, "delta_daily_sec": 150, "delta_weekly_sec": 1000,
    "delta_solstice_sec": 1900,
    "sunrise": datetime(2026, 1, 20, 8, 5), "sunset": datetime(2026, 1, 20, 17, 9),
    "dusk": datetime(2026, 1, 20, 17, 43),
    "sunset_milestone": {"time": "17:30", "days": 9},
    "sunrise_milestone": {"time": "08:00", "days": 6},
    "hour_mark": {"hours": 10, "days": 21},
    "autumn_twin": date(2025, 11, 21),
    "sunrise_shift_sec": -50, "sunset_shift_sec": 87, "noon_gain_deg": 3.4,
}


def _ctx(day=JANUARY, solar=SOLAR, today=None, analysis=None, elevation=None,
         lang="en", **more):
    from services.uplift_engine import _build_context
    weather = {"today": today or {}, "analysis": analysis or {}, "elevation": elevation}
    return _build_context(solar, weather, day, lang, **more)


# One context per signal, built to satisfy exactly its own condition.
PROBES = {
    "_turning_day": lambda: _ctx(date(2025, 12, 21)),
    "_equinox_day": lambda: _ctx(date(2026, 3, 20)),
    "_lichtmess": lambda: _ctx(date(2026, 2, 2), {**SOLAR, "delta_solstice_sec": 4260}),
    "_first_sun": lambda: _ctx(today={"is_sunny": True, "sun_hours": 6},
                               analysis={"grey_days_before": 6}),
    "_evenings_turned": lambda: _ctx(date(2025, 12, 14), {**SOLAR, "sunset_shift_sec": 9}),
    "_sun_ahead": lambda: _ctx(analysis={"next_sunny_in_days": 2, "next_sunny_weekday": 3,
                                         "next_sunny_hours": 5.6}),
    "_sun_window": lambda: _ctx(today={"sun_window": (12, 14), "sun_hours": 1.6}),
    "_solstice_countdown": lambda: _ctx(date(2025, 12, 10)),
    "_mornings_turned": lambda: _ctx(),
    "_hour_mark": lambda: _ctx(solar={**SOLAR, "hour_mark": {"hours": 9, "days": 3}}),
    "_snow": lambda: _ctx(today={"code": 73, "snow_cm": 4}),
    "_frost": lambda: _ctx(date(2026, 11, 14), today={"temp_min": -2}),
    "_mild_day": lambda: _ctx(date(2026, 11, 14), today={"temp_max": 14}),
    "_rainy_day": lambda: _ctx(date(2026, 11, 14), today={"precip": 8, "temp_max": 7}),
    "_custom": lambda: _ctx(date(2026, 12, 6), customs=True),
    "_hochnebel": lambda: _ctx(today={"low_cloud_lid": True, "is_sunny": False}),
    "_sunny_today": lambda: _ctx(today={"is_sunny": True, "sun_hours": 6.2}),
    "_sunset_milestone": lambda: _ctx(),
    "_warming": lambda: _ctx(analysis={"temp_trend": "warming", "temp_change": 3.1}),
    "_since_solstice": lambda: _ctx(),
    "_turned": lambda: _ctx(date(2025, 12, 25), {**SOLAR, "sunset_later_sec": 250}),
    "_darkest_over": lambda: _ctx(date(2025, 12, 24), {**SOLAR, "autumn_twin": date(2025, 12, 18)}),
    "_warmest_since": lambda: _ctx(today={"temp_max": 11},
                                   analysis={"warmest_since": "2025-12-28"}),
    "_pollen": lambda: _ctx(date(2026, 3, 1), pollen={"alder": 80}),
    "_fog": lambda: _ctx(today={"code": 45}),
    "_frost_clear": lambda: _ctx(today={"is_sunny": True, "sun_hours": 6, "temp_min": -4}),
    "_toads": lambda: _ctx(date(2026, 3, 5), today={"temp_min": 7, "precip": 4}),
    "_equinox_countdown": lambda: _ctx(date(2026, 3, 14)),
    "_near_shortest": lambda: _ctx(date(2026, 12, 3), {**SOLAR, "above_shortest_sec": 900}),
    "_sunrise_milestone": lambda: _ctx(),
    "_sunny_streak": lambda: _ctx(analysis={"sunny_streak": 4}),
    "_bees": lambda: _ctx(date(2026, 3, 1), today={"temp_max": 13, "sun_hours": 5}),
    "_daily_gain": lambda: _ctx(),
    "_autumn_twin": lambda: _ctx(),
    "_uv_strength": lambda: _ctx(date(2026, 3, 10), today={"uv": 3.4}),
    "_some_sun": lambda: _ctx(today={"is_sunny": False, "sun_hours": 2.4}),
    "_sunny_week": lambda: _ctx(analysis={"week_sun_hours": 30, "past_week_sun_hours": 8}),
    "_weekend_sunny": lambda: _ctx(date(2026, 1, 22), analysis={"weekend_sunny": True}),
    "_noon_sun": lambda: _ctx(),
    "_dusk_light": lambda: _ctx(),
    "_peak_light": lambda: _ctx(date(2026, 6, 25)),
    "_season": lambda: _ctx(),
}


class TestUpliftEngine:

    def test_every_signal_can_fire(self):
        """
        A signal that silently stopped matching - a renamed analysis key, a
        flipped comparison - would otherwise just quietly never be chosen.
        """
        from services.uplift_engine import SIGNALS

        assert {signal.__name__ for signal in SIGNALS} == set(PROBES), "probe list out of sync"
        for signal in SIGNALS:
            assert signal(PROBES[signal.__name__]()) is not None, f"{signal.__name__} never fires"

    @pytest.mark.parametrize('day,phase', [
        (date(2026, 10, 31), "autumn"),
        (date(2026, 11, 1), "darkening"),
        (date(2026, 12, 20), "darkening"),
        (date(2026, 12, 21), "returning_light"),
        (date(2026, 3, 19), "returning_light"),
        (date(2026, 3, 20), "spring"),
        (date(2026, 6, 21), "summer"),
        (date(2026, 9, 22), "autumn"),
    ])
    def test_phases(self, day, phase):
        from services.uplift_engine import _phase

        assert _phase(day) == phase

    def test_shrinking_days_say_nothing_about_the_light(self):
        """In autumn the light is losing, so only the season line may speak for it."""
        from services.solar_service import get_daylight_delta
        from services.uplift_engine import _signals

        october = date(2026, 10, 5)
        found = _signals(_ctx(october, get_daylight_delta(47.37, 8.54, october)))
        assert [s.key for s in found] == ["season"]

    def test_countdown_waits_for_the_last_fortnight(self):
        from services.uplift_engine import _solstice_countdown

        assert _solstice_countdown(_ctx(date(2025, 11, 20))) is None
        assert _solstice_countdown(_ctx(date(2025, 12, 7))).data["days_to_solstice"] == 14

    def test_wording_follows_strength_and_place(self):
        from services.uplift_engine import _daily_gain, _frost, _snow, _sunny_today

        assert _daily_gain(_ctx(solar={**SOLAR, "delta_daily_sec": 200})).pool == "daily_gain.fast"
        assert _snow(_ctx(today={"code": 73}, elevation=1500)).pool == "snow.alpine"
        november = date(2026, 11, 14)
        assert _snow(_ctx(november, today={"code": 73},
                          analysis={"first_snow": True})).pool == "snow.first"
        assert _frost(_ctx(november, today={"temp_min": -1},
                           analysis={"first_frost": True})).pool == "frost.first"
        assert _frost(_ctx(today={"temp_min": -1})) is None      # January: nothing new
        assert _sunny_today(_ctx(date(2026, 5, 1), today={"is_sunny": True, "sun_hours": 9})) \
            .pool == "sunny_today"

    def test_the_turn_days(self):
        """Right after the solstice: news of the turn, gains in words, no mid-December twin."""
        from services.solar_service import get_daylight_delta
        from services.uplift_engine import _autumn_twin, _since_solstice, _turned

        day = date(2026, 12, 24)
        solar = get_daylight_delta(47.37, 8.54, day)
        assert 2 * 60 < solar["sunset_later_sec"] < 6 * 60
        assert _turned(_ctx(day, solar)).data["sunset_later"] >= 2
        assert _turned(_ctx(date(2027, 1, 10), solar)) is None
        assert _autumn_twin(_ctx(day, solar)) is None

        small = {**SOLAR, "delta_solstice_sec": 150}
        assert _since_solstice(_ctx(solar=small)).data["hours_gained"] == "2 minutes"
        assert _since_solstice(_ctx(solar=small, lang="de")).data["hours_gained"] == "2 Minuten"
        assert _since_solstice(_ctx()).data["hours_gained"] == "31 minutes"

    @pytest.mark.parametrize('year', [2026, 2027, 2028])
    @pytest.mark.parametrize('lat', [45.46, 47.37, 53.55])
    def test_the_darkest_days_are_counted_not_guessed(self, year, lat):
        """The days said to be over are the darkest of the winter; each span is news once."""
        from services.solar_service import _day_length, get_daylight_delta
        from services.uplift_engine import EVENT_WEIGHT, _autumn_twin, _darkest_over
        from astral import Observer

        length = {day: _day_length(Observer(lat, 8.54), day)
                  for day in (date(year, 11, 1) + timedelta(days=n) for n in range(120))}
        news = []
        for day in (date(year, 12, 21) + timedelta(days=n) for n in range(40)):
            ctx = _ctx(day, get_daylight_delta(lat, 8.54, day))
            signal = _darkest_over(ctx)
            assert not (signal and _autumn_twin(ctx)), "one takes over from the other"
            if not signal:
                continue
            count = signal.data["darker_days"]
            darkest = sorted(length, key=length.get)[:count]
            assert max(darkest) < day and all(length[d] < length[day] for d in darkest)
            if signal.weight >= EVENT_WEIGHT:
                news.append((signal.pool.split(".")[1], day.day))
        assert [span for span, _ in news] == ["days", "week", "fortnight", "month"]
        if year == 2026:
            assert [day for _, day in news] == [23, 25, 29, 6]

    def test_one_day_away_reads_tomorrow(self):
        from services.uplift_engine import Picker, _lead, _sunset_milestone

        for d in range(10):
            ctx = _ctx(solar={**SOLAR, "sunset_milestone": {"time": "17:30", "days": 1}})
            text = _lead(ctx, _sunset_milestone(ctx), Picker("x", JANUARY + timedelta(days=d)))
            assert "1 day" not in text and "tomorrow" in text, text

    def test_the_day_of_an_event_leads_with_it(self):
        """Sechseläuten comes once a year; it must not lose a draw to the weather."""
        from services.uplift_engine import Picker, _select

        ctx = _ctx(date(2026, 4, 20), today={"is_sunny": True, "sun_hours": 7},
                   analysis={"grey_days_before": 6}, customs=True)
        for place in ("a", "b", "c", "d", "e"):
            assert _select(ctx, Picker(place, ctx.today)).pool == "custom.sechselaeuten"

    @pytest.mark.parametrize('year,advent', [(2022, date(2022, 11, 27)), (2026, date(2026, 11, 29))])
    def test_christmas_markets_run_through_advent(self, year, advent):
        from services.uplift_engine import _custom

        assert _custom(_ctx(advent - timedelta(days=1), customs=True)) is None
        assert _custom(_ctx(advent, customs=True)).pool == "custom.christmas_markets"

    def test_samichlaus_outranks_the_markets(self):
        from services.uplift_engine import _custom

        assert _custom(_ctx(date(2026, 12, 6), customs=True)).pool == "custom.samichlaus"

    def test_same_message_all_day_and_another_on_request(self):
        from services.uplift_engine import generate_uplift_data

        first = generate_uplift_data(47.37, 8.54)["text"]
        assert generate_uplift_data(47.37, 8.54)["text"] == first

        texts = [generate_uplift_data(47.37, 8.54, variant=v)["text"] for v in range(10)]
        assert all(a != b for a, b in zip(texts, texts[1:])), "the button must change something"

    def test_a_pool_is_used_up_before_a_line_returns(self):
        from services.uplift_engine import Picker

        pool = ["a", "b", "c", "d", "e"]
        days = [Picker("47.37:8.54", JANUARY + timedelta(days=d)).pick(pool, "x") for d in range(5)]
        assert sorted(days) == pool

    def test_nature_lines_do_not_come_back_within_a_week(self):
        """Changing weather must not shuffle the lines that hold all month."""
        from services import uplift_content as content
        from services.uplift_engine import Picker, _companion, _season

        weathers = [{}, {"temp_min": -3, "temp_max": 2, "sun_hours": 0}, {"precip": 6, "sun_hours": 0.5}]
        lines = []
        for d in range(28):
            ctx = _ctx(date(2027, 2, 1) + timedelta(days=d), today=weathers[d * d % 3])
            lines.append(_companion(ctx, _season(ctx), Picker("x", ctx.today)))
        month = content.NATURE["lowland"][2]
        steady = set(month["any"]["en"])
        for i, line in enumerate(lines):
            assert line not in steady or line not in lines[i + 1:i + 7], line

    def test_the_last_topics_step_back(self):
        """What the last message told of gives way, but never an event."""
        from services.uplift_engine import _signals

        before = _signals(_ctx())
        after = _signals(_ctx(seen=[before[0].key]))
        assert before[0].key not in [s.key for s in after[:3]]
        assert {s.key for s in before} == {s.key for s in after}
        assert _signals(_ctx(date(2025, 12, 21), seen=["turning_day"]))[0].key == "turning_day"

    def test_one_message_gives_one_figure_per_topic(self):
        from services.solar_service import get_daylight_delta
        from services.uplift_engine import SAME_TOPIC, Picker, _compose

        for d in range(88):
            day = date(2026, 12, 21) + timedelta(days=d)
            ctx = _ctx(day, get_daylight_delta(47.37, 8.54, day))
            topics = [SAME_TOPIC.get(s.key, s.key) for s in _compose(ctx, Picker("x", day))[2]]
            assert len(topics) == len(set(topics)), (day, topics)

    def test_tomorrow_is_not_called_by_its_weekday(self):
        from services.uplift_engine import Picker, _lead, _sun_ahead

        for d in range(10):
            ctx = _ctx(analysis={"next_sunny_in_days": 1, "next_sunny_weekday": 2, "next_sunny_hours": 5})
            text = _lead(ctx, _sun_ahead(ctx), Picker("x", JANUARY + timedelta(days=d)))
            assert "Wednesday" not in text, text

    def test_nothing_is_one_day_away(self):
        """Countdowns say "tomorrow" instead."""
        from services.uplift_engine import Picker, _equinox_countdown, _lead, _solstice_countdown

        for day, signal in ((date(2026, 12, 20), _solstice_countdown), (date(2026, 3, 19), _equinox_countdown)):
            for v in range(8):
                ctx = _ctx(day)
                assert "tomorrow" in _lead(ctx, signal(ctx), Picker("x", day, v))

    def test_the_hours_of_sun_are_named_only_while_ahead_and_only_on_dull_days(self):
        from services.uplift_engine import _sun_window

        dull = {"sun_window": (12, 14), "sun_hours": 1.6}
        assert _sun_window(_ctx(today=dull, hour=13)).data["sun_from"] == 12
        assert _sun_window(_ctx(today=dull, hour=14)) is None
        assert _sun_window(_ctx(today={**dull, "is_sunny": True})) is None
        assert _sun_window(_ctx(date(2026, 5, 1), today=dull)) is None

    def test_after_dusk_the_day_is_over(self):
        """Tonight the message drops today's sun and frost, and looks to tomorrow."""
        from services.uplift_engine import _format_facts, _signals

        sunny = {"is_sunny": True, "sun_hours": 6, "temp_min": -2, "temp_max": 4}
        tomorrow = {"is_sunny": True, "sun_hours": 5, "temp_max": 9, "weekday_index": 2}

        def ctx(evening):
            from services.uplift_engine import _build_context
            weather = {"today": sunny, "forecast": [sunny, tomorrow], "analysis": {}}
            return _build_context(SOLAR, weather, JANUARY, "en", evening=evening)

        by_day = {s.key: s for s in _signals(ctx(False))}
        by_night = {s.key: s for s in _signals(ctx(True))}
        assert {"sunny_today", "frost_clear", "dusk_light"} <= set(by_day)
        assert not {"sunny_today", "frost_clear", "dusk_light"} & set(by_night)
        assert "since_solstice" in by_night                     # the light gained still holds
        assert "sun_ahead" not in by_day
        assert by_night["sun_ahead"].pool == "sun_ahead.again"

        assert _format_facts(ctx(False))["sun"] == {"in_days": 0, "hours": 6, "temp_max": "4°C"}
        from services import uplift_content as content
        from services.uplift_engine import Picker, _lead, _season
        quiet = ctx(True)
        assert _lead(quiet, _season(quiet), Picker("x", JANUARY)) \
            in content.EVENINGS["returning_light"]["en"]

        assert _format_facts(ctx(True))["sun"] == {"in_days": 1, "hours": 5, "temp_max": "9°C"}

    def test_pollen_stays_rare(self):
        """Hay fever: pollen may only come up on one day in POLLEN_EVERY_DAYS."""
        from services.uplift_engine import POLLEN_EVERY_DAYS, Picker

        days = range(POLLEN_EVERY_DAYS * 10)
        allowed = sum(Picker("47.37:8.54", JANUARY + timedelta(days=d)).every(POLLEN_EVERY_DAYS, "pollen")
                      for d in days)
        assert allowed == 10

    @pytest.mark.parametrize('elevation,region', [
        (408, "lowland"),       # Zurich
        (1560, "alpine"),       # Davos
        (None, "lowland"),      # not reported
    ])
    def test_region_follows_elevation(self, elevation, region):
        assert _ctx(elevation=elevation).region == region

    def test_nature_lines_follow_region_and_weather(self):
        from services import uplift_content as content
        from services.uplift_engine import Picker, _companion, _season

        alpine = _ctx(date(2026, 2, 10), elevation=1500)
        line = _companion(alpine, _season(alpine), Picker("x", alpine.today))
        assert line in content.NATURE["alpine"][2]["any"]["en"]

        # What belongs to one half of the month stays there.
        half = {name: set(content.NATURE["lowland"][3][name]["en"]) for name in ("early", "late")}
        shown = {"early": set(), "late": set()}
        for d in range(31):
            day = date(2026, 3, 1) + timedelta(days=d)
            for v in range(30):
                ctx = _ctx(day)
                shown["early" if day.day <= 15 else "late"].add(_companion(ctx, _season(ctx), Picker("x", day, v)))
        assert half["early"] <= shown["early"] and not half["early"] & shown["late"]
        assert half["late"] <= shown["late"] and not half["late"] & shown["early"]

        # A frost line only on a frosty day.
        frost = content.NATURE["lowland"][10]["frost"]["en"]
        for d in range(20):
            day = date(2026, 10, 1) + timedelta(days=d)
            warm = _ctx(day, today={"temp_min": 8, "temp_max": 18})
            assert _companion(warm, _season(warm), Picker("x", day)) not in frost

    @pytest.mark.parametrize('year,expected', [
        (2019, date(2019, 4, 8)),       # moved forward out of Holy Week
        (2022, date(2022, 4, 25)),      # moved back off Easter Monday
        (2024, date(2024, 4, 15)),
        (2025, date(2025, 4, 28)),
        (2026, date(2026, 4, 20)),
    ])
    def test_sechselaeuten_date(self, year, expected):
        from services.uplift_engine import _sechselaeuten

        assert _sechselaeuten(year) == expected

    def test_customs_only_around_zurich_and_aargau(self):
        from services.uplift_engine import _custom, _in_customs_area

        assert _in_customs_area(47.37, 8.54) and _in_customs_area(47.39, 8.05)   # Zurich, Aarau
        assert not _in_customs_area(46.95, 7.45)                                 # Bern
        assert _custom(_ctx(date(2026, 12, 6), customs=False)) is None
        soon = _custom(_ctx(date(2026, 4, 17), customs=True))
        assert soon.pool == "custom.sechselaeuten_soon" and soon.data["days_until"] == 3

    def test_a_year_of_messages(self):
        """
        Every day of a year, lowland and alpine, both languages: each message
        is complete, every pool it reaches exists, and no placeholder leaks.
        """
        from services.solar_service import get_daylight_delta
        from services.uplift_engine import Picker, _compose

        weathers = [
            {},
            {"is_sunny": True, "sun_hours": 7, "temp_min": -3, "temp_max": 4, "uv": 3.2},
            {"is_sunny": False, "sun_hours": 0.5, "code": 73, "snow_cm": 5, "temp_min": -1,
             "temp_max": 1, "precip": 6, "low_cloud_lid": True},
        ]
        start = date(2026, 1, 1)
        for offset in range(365):
            day = start + timedelta(days=offset)
            solar = get_daylight_delta(47.37, 8.54, day)
            for elevation, weather in ((420, weathers[offset % 3]), (1500, weathers[(offset + 1) % 3])):
                for lang in ("en", "de"):
                    ctx = _ctx(day, solar, today=weather, elevation=elevation, lang=lang, customs=True)
                    text = " ".join(_compose(ctx, Picker("47.37:8.54", day))[:2])
                    assert text and "None" not in text, (day, lang)
                    assert not re.search(r"\{\w+\}", text), (day, lang, text)

    @pytest.mark.parametrize('lang', ['en', 'de', 'fr'])
    def test_generates_text_in_any_language(self, lang):
        from services.uplift_engine import generate_uplift_data

        result = generate_uplift_data(47.37, 8.54, lang=lang)
        assert result["text"]
        assert set(result) == {"text", "lead", "companion", "facts", "topics"}
        assert result["text"] == f"{result['lead']} {result['companion']}"

    def test_polar_night_still_gets_a_message(self):
        from services.uplift_engine import generate_uplift_data

        assert generate_uplift_data(89.0, 0.0)["text"]


class TestNeverClaimsUnbackedFacts:
    """The app must never state something it did not measure."""

    @pytest.mark.parametrize('today,expected', [
        (date(2025, 1, 10), date(2024, 12, 21)),
        (date(2025, 6, 20), date(2024, 12, 21)),
        (date(2025, 11, 15), date(2025, 6, 21)),    # no "gain" in November
        (date(2025, 12, 21), date(2025, 12, 21)),
    ])
    def test_solstice_delta_counts_from_the_last_solstice(self, today, expected):
        from services.solar_service import _last_solstice

        assert _last_solstice(today) == expected

    def test_every_template_is_backed_by_its_signal(self):
        """
        Every pool, variants included, may only use what its signal provides,
        in every language. Variants share their signal's data.
        """
        from services import uplift_content as content
        from services.uplift_engine import SIGNALS, _PLACEHOLDER

        data = {}
        for signal in SIGNALS:
            fired = signal(PROBES[signal.__name__]())
            data[fired.key] = set(fired.data)

        for name, pool in content.SIGNALS.items():
            key = name.split(".")[0]
            assert key in data, f"pool {name} belongs to no signal"
            for lang, templates in pool.items():
                for template in templates:
                    missing = set(_PLACEHOLDER.findall(template)) - data[key]
                    assert not missing, f"{name}/{lang}: {template}"

        for phase in list(content.PHASES.values()) + list(content.EVENINGS.values()):
            for templates in phase.values():
                assert not any("{" in t for t in templates), "phase lines take no figures"

    def test_every_pool_speaks_both_languages_equally(self):
        from services import uplift_content as content

        pools = list(content.SIGNALS.values()) + list(content.PHASES.values()) + \
            list(content.EVENINGS.values()) + \
            list(content.ALSO.values()) + [content.SUN_ENJOYMENT, content.GREY_LIGHT] + \
            [tag for region in content.NATURE.values() for month in region.values()
             for tag in month.values()]
        for pool in pools:
            assert len(pool["en"]) == len(pool["de"]) > 0

    def test_swiss_spelling(self):
        import inspect
        from services import uplift_content

        assert "ß" not in inspect.getsource(uplift_content)

    def test_the_sun_line_only_brings_sun(self):
        """Today's sun, else the next sunny day, else nothing - rain is not news."""
        from services.uplift_engine import _format_facts

        grey = {"is_sunny": False, "sun_hours": 0, "temp_max": 5, "precip": 6}
        some = {"is_sunny": False, "sun_hours": 2.4, "temp_max": 5}
        ahead = {"next_sunny_in_days": 3, "next_sunny_weekday": 1, "next_sunny_hours": 4.4}
        tuesday = {"in_days": 3, "hours": 4, "day": "Tuesday"}

        assert _format_facts(_ctx(today=grey))["sun"] is None
        assert _format_facts(_ctx(today=grey, analysis=ahead))["sun"] == tuesday
        assert _format_facts(_ctx(today=some))["sun"] == {"in_days": 0, "hours": 2, "temp_max": "5°C"}
        assert _format_facts(_ctx(today=some, analysis=ahead))["sun"] == tuesday
        assert _format_facts(_ctx())["sun"] is None                 # no forecast at all

    def test_sun_in_the_message_is_not_repeated_under_it(self):
        """A lead that gives the sun hours makes the sun line a repeat."""
        from services.uplift_engine import Picker, _compose, _sunny_today, generate_uplift_data

        sunny = {"is_sunny": True, "sun_hours": 6, "temp_max": 4}
        ctx = _ctx(today=sunny)
        told_of = [{s.key for s in _compose(ctx, Picker("x", JANUARY, v))[2]} for v in range(12)]
        assert any("sunny_today" in keys for keys in told_of)
        assert any("sunny_today" not in keys for keys in told_of)

        for told in ([_sunny_today(ctx)], []):
            with patch('services.uplift_engine.fetch_daily_weather',
                       return_value={"today": sunny, "forecast": [], "analysis": {}}), \
                 patch('services.uplift_engine._compose', return_value=("Lead.", "Companion.", told)):
                facts = generate_uplift_data(47.37, 8.54)["facts"]
            assert (facts["sun"] is None) is bool(told)

    def test_grey_winter_days_can_bring_the_light_outside(self):
        """By day only, and only in the cold months."""
        from services import uplift_content as content
        from services.uplift_engine import Picker, _build_context, _companion, _season

        grey = {"today": {"is_sunny": False, "sun_hours": 0.2, "temp_max": 5}, "forecast": [], "analysis": {}}

        def lines(day, evening=False, weather=grey):
            ctx = _build_context(SOLAR, weather, day, "en", evening=evening)
            return {_companion(ctx, _season(ctx), Picker("x", day + timedelta(days=d))) for d in range(60)}

        light = set(content.GREY_LIGHT["en"])
        assert light <= lines(JANUARY)
        assert not light & lines(JANUARY, evening=True)
        assert not light & lines(date(2026, 6, 10))
        assert not light & lines(JANUARY, weather={"today": {"is_sunny": True, "sun_hours": 6}})

    @pytest.mark.parametrize('day,gain', [
        (date(2026, 1, 20), 2), (date(2026, 10, 5), None), (date(2026, 5, 1), None),
        # Just after the solstice the day gains seconds, not minutes.
        (date(2026, 12, 22), None), (date(2026, 12, 27), None),
    ])
    def test_gain_only_shown_while_the_days_gain(self, day, gain):
        from services.solar_service import get_daylight_delta
        from services.uplift_engine import _format_facts

        assert _format_facts(_ctx(day, get_daylight_delta(47.37, 8.54, day)))["gain_min"] == gain

    def test_the_light_curve_spans_the_winter(self):
        from services.solar_service import get_daylight_delta, light_curve
        from services.uplift_engine import _curve

        for outside in (date(2026, 11, 30), date(2026, 12, 6), date(2027, 3, 21), date(2027, 7, 1)):
            assert light_curve(47.37, 8.54, outside) is None, outside

        before = light_curve(47.37, 8.54, date(2026, 12, 12))
        assert before["days_to_turn"] == 9 and before["today"][1] < 0.02
        assert before["points"][0][0] == 0 and before["points"][-1] == [1, 1]
        assert [month for _, month in before["months"]] == [12, 1, 2]

        february = date(2027, 2, 20)
        curve = _curve(47.37, 8.54, _ctx(february, get_daylight_delta(47.37, 8.54, february)))
        assert curve["days_to_turn"] < 0 and 0.5 < curve["today"][1] < 0.65
        assert curve["gained"] == "2 h 6 min"
        just_after = date(2026, 12, 22)
        assert _curve(47.37, 8.54, _ctx(just_after, get_daylight_delta(47.37, 8.54, just_after)))["gained"] is None

    @pytest.mark.parametrize('day,shown', [
        (date(2026, 1, 20), True), (date(2026, 12, 23), True),
        (date(2026, 11, 20), False), (date(2026, 5, 1), False),
    ])
    def test_the_returning_light_brings_one_more_sign(self, day, shown):
        from services import uplift_content as content
        from services.solar_service import get_daylight_delta
        from services.uplift_engine import Picker, _also, _select

        ctx, picker = _ctx(day, get_daylight_delta(47.37, 8.54, day)), Picker("x", day)
        also = _also(ctx, _select(ctx, picker).key, picker)
        assert bool(also) is shown
        if also:
            assert "{" not in also[1] and also[1].endswith(".")

        data = {}
        from services.uplift_engine import SIGNALS
        for signal in SIGNALS:
            fired = signal(PROBES[signal.__name__]())
            data[fired.key] = set(fired.data)
        from services.uplift_engine import _PLACEHOLDER
        for key, pool in content.ALSO.items():
            assert len(pool["en"]) == len(pool["de"]) > 0
            for templates in pool.values():
                for template in templates:
                    assert not set(_PLACEHOLDER.findall(template)) - data[key], (key, template)

    def test_template_needing_a_missing_fact_is_not_used(self):
        from services.uplift_engine import _backed

        templates = ["Backed {day_length}.", "Unbacked {bad_days}."]
        assert _backed(templates, {"day_length": "8h"}) == ["Backed {day_length}."]
        assert _backed(templates, {}) == []

    def test_no_invented_numbers_when_apis_return_nothing(self):
        from services.uplift_engine import generate_uplift_data

        with patch('services.uplift_engine.get_daylight_delta', return_value={}), \
             patch('services.uplift_engine.fetch_daily_weather', return_value={}):
            result = generate_uplift_data(47.37, 8.54, lang="en")

        assert result["facts"]["day_length"] == "--"
        assert result["facts"]["gain_min"] is None
        assert result["facts"]["sun"] is None and result["facts"]["curve"] is None
        assert "0h 0m" not in result["text"]
        assert not re.search(r'\{\w+\}', result["text"]), "raw placeholder leaked"

    def test_durations_read_as_hours_and_minutes(self):
        from services.uplift_engine import _span_text

        assert _span_text(843, "en") == "14 h 3 min"
        assert _span_text(843, "de") == "14 Std. 3 Min."
        assert _span_text(1, "de") == "1 Minute"


class TestGeocoding:

    @pytest.mark.parametrize('tz,expected', [
        ('Europe/Berlin', True),
        ('Europe/Madrid', True),
        ('Europe/London', False),    # an hour behind
        ('Europe/Helsinki', False),  # an hour ahead
        ('Africa/Algiers', False),   # same in winter, but no summer time
        (None, False),
        ('Not/AZone', False),
    ])
    def test_keeps_only_places_on_our_clock(self, tz, expected):
        from services.geocoding import on_our_clock
        assert on_our_clock(tz) is expected
