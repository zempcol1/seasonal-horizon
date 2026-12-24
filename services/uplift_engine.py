"""
Uplift Engine - what is good about today, in one short message.
Supports multiple languages (en, de).

Every message has the same shape: a lead from the strongest signal of the
day, then a companion line from nature - or, on a sunny winter day, a
suggestion for using the sun. In the returning light the lead takes one
more sign along, in a sentence of its own (content.ALSO).

- A signal is one true, good thing about today: the light gaining, sun in
  the forecast, fresh snow. Each is a function in SIGNALS returning a Signal
  with its weight, or None. The weights sit next to the condition that earns
  them, so they can be compared and tuned in one place.
- A signal names the pool its text comes from. Most use their own key; some
  pick a variant ("daily_gain.fast", "snow.alpine") so the wording follows
  how strong the signal is and where the reader is.
- Shrinking daylight has no signal. It is true, but it is not what this app
  is for. Its end has one: close to the solstice the days hardly change any
  more, and that is good news.
- Nothing is stated that was not measured. Templates declare the facts they
  need through their placeholders, and only templates whose every
  placeholder is backed are offered.
- The message stays the same all day for one place, and each pool steps
  through its lines day by day, so a line comes back only once the pool is
  used up. `variant` asks for another message.
- What the last message told of counts half the next day. The browser
  remembers those topics and sends them along; the server keeps nothing.
- After dusk the day is over. Signals about today's daytime step back, and
  the weather shown is tomorrow's - see DAYTIME_ONLY.
"""

import random
import re
from dataclasses import dataclass, field, replace
from datetime import date, timedelta

from config import now as local_now
from services.solar_service import get_daylight_delta, light_curve
from services.weather_service import (FOG_CODES, SNOW_CODES, fetch_daily_weather,
                                      fetch_pollen)
from services import uplift_content as content

# Above this the spring signs come late and snow plays a bigger part, so the
# mountains get their own nature content.
ALPINE_ELEVATION_M = 800

COLD_PHASES = frozenset(["darkening", "returning_light"])

TOP_N = 3  # how many of the strongest signals enter the weighted draw

# A signal this strong is the day's news - the solstice, the equinox,
# Sechseläuten. It leads today's message instead of entering the draw;
# "another thought" can still bring up the rest.
EVENT_WEIGHT = 90

# Pollen is real evidence of spring, and bad news for anyone with hay fever.
# So it is only ever considered on one day in this many, per place - rare on
# purpose. Keep it rare.
POLLEN_EVERY_DAYS = 7
POLLEN_BY_MONTH = {2: "alder", 3: "alder", 4: "birch", 5: "grass", 6: "grass"}
POLLEN_NOTICEABLE = 20   # grains per m³

# How long after the solstice "the year has turned" is news.
TURNED_DAYS = 12

# The darkest days of the year lie on both sides of the solstice, so half of
# them are over by then, and every day after it puts two more behind us. The
# day one of these spans is complete - a week of them around Christmas - is
# the day's news.
DARKEST_SPANS = {3: "days", 7: "week", 14: "fortnight", 30: "month"}

# Signals that tell of the same thing. A message takes at most one of each
# group, so it never gives two figures for one sunset.
SAME_TOPIC = {
    "turned": "sunset", "sunset_milestone": "sunset", "evenings_turned": "sunset", "dusk_light": "sunset",
    "mornings_turned": "sunrise", "sunrise_milestone": "sunrise",
    "since_solstice": "day length", "daily_gain": "day length", "hour_mark": "day length",
    "autumn_twin": "day length", "darkest_over": "day length",
}

# On one day in this many the nature line is one that fits the day's weather.
WEATHER_LINE_EVERY_DAYS = 3

# Within this many minutes of the shortest day, the year "stands almost still".
NEAR_SHORTEST_MIN = 20

# Signals about today's daytime: its sun, its fog, its frosty morning. After
# dusk they are yesterday's news, so the evening message leaves them out. What
# stays holds at night as well - the light gained, snow on the ground, the
# days ahead.
DAYTIME_ONLY = frozenset([
    "sunny_today", "some_sun", "first_sun", "sunny_streak", "frost_clear", "frost",
    "fog", "hochnebel", "warmest_since", "mild_day", "rainy_day", "uv_strength",
    "dusk_light", "bees", "pollen", "sun_window",
])

# What counts as a mild day, and as a wet one, in the weeks before the solstice.
MILD_DAY_C = 12
RAINY_DAY_MM = 5

# Customs are a local special for the Zurich and Aargau area. A box, not the
# real borders: it takes in a strip of the neighbours, which is close enough.
CUSTOMS_LAT = (47.13, 47.70)
CUSTOMS_LON = (7.70, 9.00)


# ===== Formatting =====

def _span_text(minutes, lang):
    """Minutes for a sentence: "22 minutes", "1 h 13 min" / "22 Minuten", "1 Std. 13 Min."."""
    hours, mins = abs(minutes) // 60, abs(minutes) % 60
    if hours and not mins:
        return f"{hours} {_noun(hours, 'hours', lang)}"
    if not hours:
        return f"{mins} {_noun(mins, 'minutes', lang)}"
    return f"{hours} Std. {mins} Min." if lang == "de" else f"{hours} h {mins} min"


def _clock(moment):
    return moment.strftime("%H:%M") if moment else "--:--"


def _format_date(day, lang):
    """ "28 October" / "28. Oktober" """
    month = (content.MONTHS.get(lang) or content.MONTHS["en"])[day.month - 1]
    return f"{day.day}. {month}" if lang == "de" else f"{day.day} {month}"


# Nouns that follow a number. Templates take the word as a placeholder so a
# count of one does not read as "1 minutes".
_NOUNS = {
    "en": {"minutes": ("minute", "minutes"),
           "hours": ("hour", "hours"),
           "days": ("day", "days"),
           "days_dat": ("day", "days")},
    "de": {"minutes": ("Minute", "Minuten"),
           "hours": ("Stunde", "Stunden"),
           "days": ("Tag", "Tage"),
           "days_dat": ("Tag", "Tagen")},   # "in 1 Tag" / "in 3 Tagen"
}


def _noun(count, kind, lang):
    """The right form of a counted noun - "1 Minute" but "4 Minuten"."""
    forms = _NOUNS.get(lang, _NOUNS["en"])[kind]
    return forms[0] if abs(count) == 1 else forms[1]


def _counted(count, *kinds, lang):
    """A count's nouns, ready to drop into a template."""
    return {kind: _noun(count, kind, lang) for kind in kinds}


def _countdown(key, days, lang):
    """
    A count of days, plus "tomorrow" / "in 3 days" as {when}.

    At one day the count itself is left out, which drops the templates that
    would read "count 1 day" and leaves those saying "tomorrow".
    """
    data = {"when": _when(days, lang), **_counted(days, "days", "days_dat", lang=lang)}
    if days != 1:
        data[key] = days
    return data


def _when(days, lang):
    """ "today", "tomorrow" or "in 3 days" """
    if lang == "de":
        return {0: "heute", 1: "morgen"}.get(days, f"in {days} Tagen")
    return {0: "today", 1: "tomorrow"}.get(days, f"in {days} days")


def _weekday_name(index, lang):
    """Localized weekday name for a 0=Monday index."""
    return (content.WEEKDAYS.get(lang) or content.WEEKDAYS["en"])[index]


def _localized(data, lang):
    """The entry for this language, falling back to English."""
    return data.get(lang) or data.get("en") or []


_PLACEHOLDER = re.compile(r"\{(\w+)")


def _backed(templates, data):
    """
    The templates whose every placeholder is backed by real data.

    Templates asking for a fact we could not measure are dropped rather than
    rendered, so the app never shows an unbacked claim or a raw "{placeholder}".
    """
    return [t for t in templates if all(k in data for k in _PLACEHOLDER.findall(t))]


@dataclass(frozen=True)
class Picker:
    """
    Chooses lines so that one place sees something new each day.

    Each pool steps through its lines one day at a time, from a starting
    point that depends on the place, so a line comes back only after the
    whole pool has been used; random drawing repeated far sooner. `variant`
    moves every pool one step further, so asking for another message always
    changes it.
    """
    place: str
    day: date
    variant: int = 0

    def pick(self, pool, name, every=1):
        """The pool's line for today; `every` is for pools used only one day in so many."""
        if not pool:
            return None
        start = random.Random(f"{self.place}:{name}").randrange(1000)
        return pool[(start + self.day.toordinal() // every + self.variant) % len(pool)]

    def rng(self, name=""):
        """For the weighted draws of the lead and the sign beside it."""
        return random.Random(f"{self.place}:{self.day}:{self.variant}{name}")

    def every(self, days, name):
        """True on one day in `days` for this place - for things kept rare."""
        start = random.Random(f"{self.place}:{name}").randrange(days)
        return (self.day.toordinal() + start) % days == 0


# ===== Where and when =====

def _region(elevation):
    """
    Lowland or alpine, used to pick nature observations that fit.

    The app is tuned for one climate band - Switzerland, Germany, Austria,
    the Benelux, northern France and Italy - so height is what separates
    one place from another. Unknown elevation counts as lowland.
    """
    if elevation is not None and elevation >= ALPINE_ELEVATION_M:
        return "alpine"
    return "lowland"


def _in_customs_area(lat, lon):
    return CUSTOMS_LAT[0] <= lat <= CUSTOMS_LAT[1] and CUSTOMS_LON[0] <= lon <= CUSTOMS_LON[1]


def _phase(day):
    """
    Where the year stands:

        darkening        1 Nov - 20 Dec   cosiness; the solstice countdown at the end
        returning_light  21 Dec - 19 Mar  the heart of the app: signals that spring is coming
        spring           20 Mar - 20 Jun
        summer           21 Jun - 21 Sep
        autumn           22 Sep - 31 Oct
    """
    month_day = (day.month, day.day)
    if month_day >= (12, 21) or month_day < (3, 20):
        return "returning_light"
    if month_day < (6, 21):
        return "spring"
    if month_day < (9, 22):
        return "summer"
    if month_day < (11, 1):
        return "autumn"
    return "darkening"


@dataclass(frozen=True)
class Context:
    """
    Everything the signals read, gathered once.

    `solar` is empty where the sun neither rises nor sets, and `weather` is
    empty without a forecast; signals that need them then stay silent.
    """
    today: date
    lang: str
    region: str
    phase: str
    solar: dict
    weather: dict       # today's row of the forecast
    analysis: dict      # what stands out in the week ahead and the month behind
    customs: bool = False
    pollen: dict = field(default_factory=dict)
    evening: bool = False                           # after dusk
    tomorrow: dict = field(default_factory=dict)    # tomorrow's row of the forecast
    hour: int = 0                                   # on the clock, for what is over by the afternoon
    seen: frozenset = frozenset()                   # keys of the signals in the reader's last message

    @property
    def is_cold(self):
        return self.phase in COLD_PHASES

    @property
    def is_winter_sun(self):
        """November to February, when the sun stands low and a sunny day is a reason to go out."""
        return self.is_cold and self.today.month != 3

    @property
    def outlook(self):
        """The weather still ahead: today's, or tomorrow's once it is evening."""
        return self.tomorrow if self.evening and self.tomorrow else self.weather


def _build_context(solar, weather, today, lang, customs=False, pollen=None, evening=False,
                   hour=0, seen=()):
    forecast = weather.get("forecast") or []
    return Context(
        evening=evening,
        hour=hour,
        seen=frozenset(seen),
        tomorrow=forecast[1] if len(forecast) > 1 else {},
        today=today,
        lang=lang,
        region=_region(weather.get("elevation")),
        phase=_phase(today),
        solar=solar,
        weather=weather.get("today", {}),
        analysis=weather.get("analysis", {}),
        customs=customs,
        pollen=pollen or {},
    )


# ===== Signals =====

@dataclass(frozen=True)
class Signal:
    key: str
    weight: int
    data: dict
    pool: str = None    # content pool, when not the key itself


# -- light: calculated, so always there unless the sun never rises

def _turning_day(ctx):
    """The winter solstice itself."""
    if (ctx.today.month, ctx.today.day) != (12, 21):
        return None
    return Signal("turning_day", 95, {})


def _equinox_day(ctx):
    """20 March: day and night equal, and the bright half begins."""
    if (ctx.today.month, ctx.today.day) != (3, 20):
        return None
    return Signal("equinox_day", 90, {})


def _lichtmess(ctx):
    """
    2 February. The old saying - "an Lichtmess ist der Tag eine Stunde
    länger" - checked against the actual gain before it is repeated.
    Kept low-key on purpose: one candidate among others on its one day,
    not an event that always leads.
    """
    minutes = int(ctx.solar.get("delta_solstice_sec", 0) // 60)
    if (ctx.today.month, ctx.today.day) != (2, 2) or minutes < 60:
        return None
    return Signal("lichtmess", 65, {"hours_gained": _span_text(minutes, ctx.lang)})


def _solstice_countdown(ctx):
    """The last fortnight before the shortest day; earlier it is too far off."""
    if ctx.phase != "darkening":
        return None
    days = (date(ctx.today.year, 12, 21) - ctx.today).days
    if days > 14:
        return None
    return Signal("solstice_countdown", 80, _countdown("days_to_solstice", days, ctx.lang))


def _near_shortest(ctx):
    """
    From about the start of December the day is within minutes of its
    shortest: the losing is as good as over, weeks before the solstice.
    """
    left = ctx.solar.get("above_shortest_sec")
    if ctx.phase != "darkening" or left is None or not 60 <= left <= NEAR_SHORTEST_MIN * 60:
        return None
    minutes = int(left // 60)
    days = (date(ctx.today.year, 12, 21) - ctx.today).days
    return Signal("near_shortest", 65, {
        "minutes_left": minutes, **_counted(minutes, "minutes", lang=ctx.lang),
        "days_to_solstice": days, **_counted(days, "days", lang=ctx.lang),
    })


def _equinox_countdown(ctx):
    """The last ten days before day and night are equal."""
    if ctx.phase != "returning_light" or ctx.today.month != 3:
        return None
    days = (date(ctx.today.year, 3, 20) - ctx.today).days
    if not 1 <= days <= 10:
        return None
    return Signal("equinox_countdown", 65, _countdown("days_to_equinox", days, ctx.lang))


def _evenings_turned(ctx):
    """Mid-December: sunsets get later again while the day is still shrinking."""
    if ctx.phase != "darkening" or ctx.solar.get("sunset_shift_sec", 0) <= 0:
        return None
    return Signal("evenings_turned", 85, {"sunset": _clock(ctx.solar["sunset"])})


def _mornings_turned(ctx):
    """From early January the sunrise comes earlier again - news for a month."""
    if ctx.phase != "returning_light" or ctx.solar.get("sunrise_shift_sec", 0) >= 0:
        return None
    return Signal("mornings_turned", 80 if ctx.today.month == 1 else 50,
                  {"sunrise": _clock(ctx.solar["sunrise"])})


def _hour_mark(ctx):
    """The day passing a whole hour - today, or soon."""
    mark = ctx.solar.get("hour_mark")
    if ctx.phase not in ("returning_light", "spring") or not mark:
        return None
    days = mark["days"]
    return Signal("hour_mark", 80 if days == 0 else 60, {
        "hours_mark": mark["hours"], **_countdown("days_until", days, ctx.lang),
    }, pool="hour_mark.today" if days == 0 else "hour_mark")


def _since_solstice(ctx):
    minutes = int(ctx.solar.get("delta_solstice_sec", 0) // 60)
    if ctx.phase != "returning_light" or minutes < 2:     # "1 minute" reads oddly; "turned" covers it
        return None
    return Signal("since_solstice", 70, {"hours_gained": _span_text(minutes, ctx.lang)})


def _days_since_solstice(ctx):
    return (ctx.today - date(ctx.today.year if ctx.today.month == 12 else ctx.today.year - 1,
                             12, 21)).days


def _turned(ctx):
    """
    The first days after the solstice, when the gain is still seconds and
    the other signals have little to count. The evenings are already
    measurably later, so that is the figure to give.
    """
    since = _days_since_solstice(ctx)
    if ctx.phase != "returning_light" or not 1 <= since <= TURNED_DAYS:
        return None
    data = {"days_since": since, **_counted(since, "days", lang=ctx.lang)}
    later = int((ctx.solar.get("sunset_later_sec") or 0) // 60)
    if later >= 1:
        data.update(sunset_later=later, **_counted(later, "minutes", lang=ctx.lang))
    return Signal("turned", 82, data)


def _darkest_over(ctx):
    """
    Every day between today and its twin before the solstice was darker than
    today, so those are the darkest days of the year, and they are over. Once
    the twin lies in November, _autumn_twin has the better story.
    """
    twin = ctx.solar.get("autumn_twin")
    if ctx.phase != "returning_light" or not twin or twin.month != 12:
        return None
    darker, since = (ctx.today - twin).days - 1, _days_since_solstice(ctx)
    if darker < min(DARKEST_SPANS):
        return None
    data = {"darker_days": darker, "days_since": since, **_counted(since, "days", lang=ctx.lang)}
    for days, span in DARKEST_SPANS.items():
        if days in (darker, darker - 1):        # two more each day, so this holds once
            return Signal("darkest_over", EVENT_WEIGHT, data, pool=f"darkest_over.{span}")
    return Signal("darkest_over", 70, data)


def _autumn_twin(ctx):
    """
    The day is back to the length it had on a date people remember - which
    a day in mid-December is not, so the twin has to lie a while back.
    """
    twin = ctx.solar.get("autumn_twin")
    if ctx.phase != "returning_light" or not twin or (twin.month, twin.day) > (11, 30):
        return None
    return Signal("autumn_twin", 60, {"twin_date": _format_date(twin, ctx.lang)})


def _daily_gain(ctx):
    delta = int(ctx.solar.get("delta_daily_sec", 0) // 60)
    if ctx.phase not in ("returning_light", "spring") or delta < 1:
        return None
    return Signal("daily_gain", 60 if ctx.phase == "returning_light" else 45, {
        "delta": delta,
        **_counted(delta, "minutes", lang=ctx.lang),
        "day_length": _span_text(int(ctx.solar["day_len_sec"] // 60), ctx.lang),
        "sunrise": _clock(ctx.solar["sunrise"]),
        "sunset": _clock(ctx.solar["sunset"]),
    }, pool="daily_gain.fast" if delta >= 3 else "daily_gain")


def _sunset_milestone(ctx):
    """The next half hour the sunset crosses - exact, since it is calculated."""
    milestone = ctx.solar.get("sunset_milestone")
    if ctx.phase not in ("returning_light", "spring") or not milestone:
        return None
    return Signal("sunset_milestone", 75 if ctx.phase == "returning_light" else 55, {
        "milestone_time": milestone["time"],
        **_countdown("milestone_days", milestone["days"], ctx.lang),
        "sunset": _clock(ctx.solar["sunset"]),
    })


def _sunrise_milestone(ctx):
    """The mornings' counterpart: sunrise before the next half hour."""
    milestone = ctx.solar.get("sunrise_milestone")
    if ctx.phase not in ("returning_light", "spring") or not milestone:
        return None
    return Signal("sunrise_milestone", 65 if ctx.phase == "returning_light" else 45, {
        "milestone_time": milestone["time"],
        **_countdown("milestone_days", milestone["days"], ctx.lang),
        "sunrise": _clock(ctx.solar["sunrise"]),
    })


def _noon_sun(ctx):
    """The sun climbing higher at midday - it gets stronger, not just longer."""
    gain = ctx.solar.get("noon_gain_deg", 0)
    if ctx.phase != "returning_light" or gain < 2:
        return None
    return Signal("noon_sun", 50, {"noon_gain": round(gain)})


def _dusk_light(ctx):
    """Usable light lasts well past sunset - civil dusk, not the sunset, ends the day."""
    dusk = ctx.solar.get("dusk")
    if ctx.phase not in COLD_PHASES or not dusk:
        return None
    return Signal("dusk_light", 45, {"dusk": _clock(dusk), "sunset": _clock(ctx.solar["sunset"])})


def _peak_light(ctx):
    if ctx.phase != "summer" or ctx.today.month not in (6, 7) or not ctx.solar:
        return None
    return Signal("peak_light", 45, {
        "day_length": _span_text(int(ctx.solar["day_len_sec"] // 60), ctx.lang),
        "sunset": _clock(ctx.solar["sunset"]),
    })


# -- weather: from the forecast and the month behind it, so absent without one

def _sun_hours_data(hours, lang):
    hours = max(1, round(hours))
    return {"sun_hours": hours, **_counted(hours, "hours", lang=lang)}


def _first_sun(ctx):
    """Sun after a run of grey days - the day people notice most."""
    grey = ctx.analysis.get("grey_days_before") or 0
    if not ctx.weather.get("is_sunny") or grey < 4:
        return None
    return Signal("first_sun", 88 if ctx.is_cold else 70, {
        "grey_days": grey,
        **_counted(grey, "days", "days_dat", lang=ctx.lang),
        **_sun_hours_data(ctx.weather["sun_hours"], ctx.lang),
    })


def _sun_ahead(ctx):
    """
    Not much sun today, but a sunny day within the next four. In the evening
    of a sunny day, tomorrow's sun is worth saying too.
    """
    if ctx.evening and ctx.weather.get("is_sunny") and ctx.tomorrow.get("is_sunny"):
        return Signal("sun_ahead", 85 if ctx.is_cold else 60, {
            "when": _when(1, ctx.lang),
            **_sun_hours_data(ctx.tomorrow["sun_hours"], ctx.lang),
        }, pool="sun_ahead.again")
    days = ctx.analysis.get("next_sunny_in_days")
    if days is None or days > 4:
        return None
    data = {"when": _when(days, ctx.lang),
            **_sun_hours_data(ctx.analysis["next_sunny_hours"], ctx.lang)}
    if days > 1:        # nobody calls tomorrow by its weekday
        data["sunny_day"] = _weekday_name(ctx.analysis["next_sunny_weekday"], ctx.lang)
    return Signal("sun_ahead", 85 if ctx.is_cold else 60, data,
                  pool="sun_ahead.tomorrow" if days == 1 else "sun_ahead")


def _sun_window(ctx):
    """
    A dull day whose sun comes nearly all within two hours: the one day on
    which knowing the time is worth something. Over once those hours are.
    """
    window = ctx.weather.get("sun_window")
    if not ctx.is_cold or not window or ctx.weather.get("is_sunny") or ctx.hour >= window[1]:
        return None
    return Signal("sun_window", EVENT_WEIGHT, {
        "sun_from": window[0], "sun_to": window[1],
        **_sun_hours_data(ctx.weather.get("sun_hours") or 1, ctx.lang),
    })


def _hochnebel(ctx):
    """
    A low lid of cloud with clear sky above it - the plateau's winter grey,
    with sun a few hundred metres up. Read from the cloud layers, so it is
    measured, not guessed. Only below the lid, and not once the sun is out.
    """
    if ctx.region != "lowland" or not ctx.weather.get("low_cloud_lid") \
            or ctx.weather.get("is_sunny") or ctx.phase == "summer":
        return None
    return Signal("hochnebel", 78, {})


def _snow(ctx):
    """Good news in autumn and winter; from the equinox on it no longer is."""
    snow_cm = ctx.weather.get("snow_cm") or 0
    if ctx.phase in ("spring", "summer") or ctx.weather.get("code") not in SNOW_CODES and snow_cm < 1:
        return None
    if ctx.analysis.get("first_snow") and ctx.phase in ("autumn", "darkening"):
        return Signal("snow", 88, {}, pool="snow.first")
    if ctx.region == "alpine":
        pool = "snow.alpine"
    else:
        pool = "snow.fresh" if snow_cm >= 2 else "snow"
    return Signal("snow", 80 if ctx.is_cold else 50, {"snow_cm": round(snow_cm)}, pool=pool)


def _sunny_today(ctx):
    if not ctx.weather.get("is_sunny"):
        return None
    return Signal("sunny_today", 75 if ctx.is_cold else 50,
                  _sun_hours_data(ctx.weather["sun_hours"], ctx.lang),
                  pool="sunny_today.winter" if ctx.is_winter_sun else "sunny_today")


def _warmest_since(ctx):
    """The warmest day in weeks - in the cold half that is news, in summer it is heat."""
    since = ctx.analysis.get("warmest_since")
    high = ctx.weather.get("temp_max")
    if since is None or high is None or ctx.phase == "summer":
        return None
    if since == "":
        since_day, pool = ctx.today - timedelta(days=30), "warmest_since.month"
    else:
        since_day, pool = date.fromisoformat(since), "warmest_since"
        if (ctx.today - since_day).days < 14:
            return None
    return Signal("warmest_since", 70 if ctx.is_cold else 55, {
        "temp_high": f"{round(high)}°C",
        "since_date": _format_date(since_day, ctx.lang),
    }, pool=pool)


def _uv_strength(ctx):
    """Late winter: the UV index says the sun has real strength again."""
    uv = ctx.weather.get("uv")
    if ctx.phase != "returning_light" or uv is None or uv < 3:
        return None
    return Signal("uv_strength", 60, {"uv": round(uv)})


def _sunny_week(ctx):
    """A week ahead with clearly more sun than the week behind."""
    ahead = ctx.analysis.get("week_sun_hours")
    behind = ctx.analysis.get("past_week_sun_hours")
    if ahead is None or behind is None or ahead < 15 or ahead < behind * 1.5:
        return None
    return Signal("sunny_week", 55, {
        "week_hours": round(ahead), "past_week_hours": round(behind),
    })


def _fog(ctx):
    if ctx.weather.get("code") not in FOG_CODES:
        return None
    return Signal("fog", 70, {}, pool="fog.alpine" if ctx.region == "alpine" else "fog")


def _frost_clear(ctx):
    """A freezing night followed by a sunny day - the best kind of winter day."""
    low = ctx.weather.get("temp_min")
    if not ctx.is_cold or low is None or low > 0 or not ctx.weather.get("is_sunny"):
        return None
    return Signal("frost_clear", 70, {"temp_low": f"{round(low)}°C"})


def _frost(ctx):
    """
    A night at or below freezing as the year winds down - and the first one
    of the season, which is news. Later in winter frost is the normal state.
    """
    low = ctx.weather.get("temp_min")
    if ctx.phase not in ("autumn", "darkening") or low is None or low > 0:
        return None
    first = ctx.analysis.get("first_frost")
    return Signal("frost", 80 if first else 55, {"temp_low": f"{round(low)}°C"},
                  pool="frost.first" if first else "frost")


def _mild_day(ctx):
    """Late in the year, a day mild enough to notice."""
    high = ctx.weather.get("temp_max")
    if ctx.phase != "darkening" or high is None or high < MILD_DAY_C:
        return None
    return Signal("mild_day", 60, {"temp_high": f"{round(high)}°C"})


def _rainy_day(ctx):
    """A properly wet day in the dark weeks: a reason to stay in, and enjoy it."""
    if ctx.phase != "darkening" or (ctx.weather.get("precip") or 0) < RAINY_DAY_MM \
            or ctx.weather.get("code") in SNOW_CODES or (ctx.weather.get("snow_cm") or 0) >= 1:
        return None
    return Signal("rainy_day", 50, {})


def _warming(ctx):
    """Milder days ahead - worth most in the cold months, not needed in summer."""
    trend = ctx.analysis.get("temp_trend")
    if ctx.phase == "summer" or trend not in ("warming", "warming_strong"):
        return None
    weight = (75 if trend == "warming_strong" else 55) + (10 if ctx.is_cold else 0)
    return Signal("warming", weight,
                  {"temp_change": f"{abs(ctx.analysis.get('temp_change', 0)):.0f}"})


def _sunny_streak(ctx):
    streak = ctx.analysis.get("sunny_streak", 0)
    if streak < 3:
        return None
    return Signal("sunny_streak", 65, {
        "streak_days": streak, **_counted(streak, "days", lang=ctx.lang),
    })


def _some_sun(ctx):
    """A dull winter day that still has an hour or two of sun in it."""
    hours = ctx.weather.get("sun_hours")
    if not ctx.is_cold or ctx.weather.get("is_sunny") or hours is None or hours < 1:
        return None
    return Signal("some_sun", 55, _sun_hours_data(hours, ctx.lang))


def _weekend_sunny(ctx):
    """Thursday and Friday, when the weekend is close enough to plan."""
    if ctx.today.weekday() not in (3, 4) or not ctx.analysis.get("weekend_sunny"):
        return None
    return Signal("weekend_sunny", 55, {})


# -- nature, tied to what was measured

def _bees(ctx):
    """Late winter warmth: above about ten degrees, in sun, the bees fly."""
    high = ctx.weather.get("temp_max")
    if ctx.today.month not in (2, 3) or high is None or high < 10 \
            or (ctx.weather.get("sun_hours") or 0) < 3:
        return None
    return Signal("bees", 62, {"temp_high": f"{round(high)}°C"})


def _toads(ctx):
    """Mild, wet nights in early spring send the toads to their ponds."""
    low, wet = ctx.weather.get("temp_min"), ctx.weather.get("precip") or 0
    if ctx.today.month not in (2, 3, 4) or ctx.region != "lowland" \
            or low is None or low < 5 or wet < 1:
        return None
    return Signal("toads", 66, {})


def _pollen(ctx):
    """Kept rare on purpose - see POLLEN_EVERY_DAYS."""
    kind = POLLEN_BY_MONTH.get(ctx.today.month)
    if not kind or ctx.pollen.get(kind, 0) < POLLEN_NOTICEABLE:
        return None
    return Signal("pollen", 70, {}, pool=f"pollen.{kind}")


# -- customs, a local special for Zurich and Aargau

def _easter(year):
    """Easter Sunday (Gregorian), after Meeus/Jones/Butcher."""
    a, b, c = year % 19, year // 100, year % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month, day = divmod(h + l - 7 * m + 114, 31)
    return date(year, month, day + 1)


def _nth_weekday(year, month, weekday, n):
    """The n-th given weekday (0=Monday) of a month."""
    first = date(year, month, 1)
    return first + timedelta(days=(weekday - first.weekday()) % 7 + 7 * (n - 1))


def _sechselaeuten(year):
    """
    Third Monday in April - moved a week later when that is Easter Monday,
    a week earlier when it falls in Holy Week. Checked against 2019 (8 Apr),
    2022 (25 Apr), 2024 (15 Apr) and 2025 (28 Apr).
    """
    day = _nth_weekday(year, 4, 0, 3)
    easter = _easter(year)
    if day == easter + timedelta(days=1):
        return day + timedelta(days=7)
    if easter - timedelta(days=7) < day < easter:
        return day - timedelta(days=7)
    return day


def _first_advent(year):
    """The fourth Sunday before Christmas."""
    christmas = date(year, 12, 25)
    fourth = christmas - timedelta(days=(christmas.weekday() + 1) % 7 or 7)
    return fourth - timedelta(days=21)


def _customs(year):
    """(pool, first day, last day, weight) - when each custom's lines hold."""
    sechselaeuten = _sechselaeuten(year)
    knabenschiessen = _nth_weekday(year, 9, 5, 2)      # second Saturday of September
    return [
        ("custom.sechselaeuten_soon", sechselaeuten - timedelta(days=7),
         sechselaeuten - timedelta(days=1), 80),
        ("custom.sechselaeuten", sechselaeuten, sechselaeuten, EVENT_WEIGHT),
        ("custom.knabenschiessen", knabenschiessen, knabenschiessen + timedelta(days=2),
         EVENT_WEIGHT),
        ("custom.samichlaus", date(year, 12, 6), date(year, 12, 6), EVENT_WEIGHT),
        ("custom.christmas_markets", _first_advent(year), date(year, 12, 23), 55),
    ]


def _custom(ctx):
    """Today's custom, if any - the strongest, where two overlap."""
    current = [c for c in _customs(ctx.today.year) if c[1] <= ctx.today <= c[2]]
    if not ctx.customs or not current:
        return None
    pool, _, last, weight = max(current, key=lambda c: c[3])
    days = (last - ctx.today).days + 1 if pool.endswith("_soon") else 0
    return Signal("custom", weight, _countdown("days_until", days, ctx.lang), pool=pool)


def _season(ctx):
    """Always matches - a line about the phase of the year."""
    return Signal("season", 30, {})


SIGNALS = (
    _turning_day,           # 95, event
    _equinox_day,           # 90, event
    _custom,                # 90 event / 80 soon / 55 season
    _darkest_over,          # 90 event / 70
    _sun_window,            # 90, on a handful of days a winter
    _first_sun,             # 88 / 70
    _evenings_turned,       # 85
    _turned,                # 82
    _sun_ahead,             # 85 / 60
    _solstice_countdown,    # 80
    _mornings_turned,       # 80 / 50
    _hour_mark,             # 80 / 60
    _snow,                  # 88 first / 80 / 50
    _hochnebel,             # 78
    _sunny_today,           # 75 / 50
    _sunset_milestone,      # 75 / 55
    _warming,               # 55-85
    _since_solstice,        # 70
    _warmest_since,         # 70 / 55
    _pollen,                # 70, on rare days only
    _fog,                   # 70
    _frost_clear,           # 70
    _frost,                 # 80 first / 55
    _toads,                 # 66
    _equinox_countdown,     # 65
    _near_shortest,         # 65
    _lichtmess,             # 65, low-key on purpose
    _sunrise_milestone,     # 65 / 45
    _sunny_streak,          # 65
    _bees,                  # 62
    _daily_gain,            # 60 / 45
    _mild_day,              # 60
    _autumn_twin,           # 60
    _uv_strength,           # 60
    _some_sun,              # 55
    _sunny_week,            # 55
    _weekend_sunny,         # 55
    _noon_sun,              # 50
    _rainy_day,             # 50
    _dusk_light,            # 45
    _peak_light,            # 45
    _season,                # 30, always matches
)


def _signals(ctx):
    """
    Every signal that holds today - or still holds tonight - strongest first.
    What the reader's last message was about counts half, unless it is an event.
    """
    found = [s for s in (signal(ctx) for signal in SIGNALS) if s is not None]
    if ctx.evening:
        found = [s for s in found if s.key not in DAYTIME_ONLY]
    found = [replace(s, weight=s.weight // 2) if s.key in ctx.seen and s.weight < EVENT_WEIGHT else s
             for s in found]
    return sorted(found, key=lambda s: s.weight, reverse=True)


def _select(ctx, picker):
    """The day's event if there is one, otherwise a draw from the strongest few."""
    top = _signals(ctx)[:TOP_N]
    if top[0].weight >= EVENT_WEIGHT and picker.variant == 0:
        return top[0]
    return picker.rng().choices(top, weights=[s.weight for s in top])[0]


# ===== Text =====

# Leads that observe the sun without suggesting anything, so in winter the
# companion can be the one invitation: go out into it.
_SUNNY_LEADS = frozenset(["sunny_today", "frost_clear", "first_sun"])


def _conditions(weather, month):
    """Which of the nature lines' weather tags hold today."""
    if not weather:
        return set()
    sun, low, high = weather.get("sun_hours"), weather.get("temp_min"), weather.get("temp_max")
    checks = {
        "sunny": weather.get("is_sunny"),
        "grey": sun is not None and sun < 1,
        "wet": (weather.get("precip") or 0) >= 2,
        "frost": low is not None and low <= 0,
        "snow": weather.get("code") in SNOW_CODES or (weather.get("snow_cm") or 0) > 0,
        # Fifteen degrees are a warm day in March, but not in July.
        "warm": high is not None and high >= (20 if 5 <= month <= 9 else 15),
        "cold": high is not None and high <= 3,
    }
    return {name for name, holds in checks.items() if holds}


def _lead(ctx, signal, picker):
    if signal.key != "season":
        name = signal.pool or signal.key
        pool = content.SIGNALS[name]
    elif ctx.evening and ctx.phase in content.EVENINGS:
        name, pool = f"evening.{ctx.phase}", content.EVENINGS[ctx.phase]
    else:
        name, pool = f"phase.{ctx.phase}", content.PHASES[ctx.phase]
    template = picker.pick(_backed(_localized(pool, ctx.lang), signal.data), name)
    return template.format(**signal.data) if template else None


def _companion(ctx, lead, picker):
    """
    One line from nature, or a nudge outside when the winter sun is out.

    Most lines hold all month or for one half of it. Those tagged with a
    weather are only offered when it holds, so frost is mentioned on frosty
    days, and they get days of their own: mixed in, they would change the
    length of the pool from day to day and bring lines back too soon.
    """
    if ctx.is_winter_sun and lead.key in _SUNNY_LEADS:
        return picker.pick(_localized(content.SUN_ENJOYMENT, ctx.lang), "sun_enjoyment")

    month, name = content.NATURE[ctx.region][ctx.today.month], f"nature.{ctx.region}.{ctx.today.month}"
    weather = _conditions(ctx.outlook, ctx.today.month)

    def lines(tags):
        return [line for tag, pool in month.items() if tag in tags
                for line in _localized(pool, ctx.lang)]

    fitting = lines(weather)
    # A grey winter day gets its own invitation now and then: it is still far
    # brighter outside than in. By day only - at night that is not true.
    if ctx.is_cold and "grey" in weather and not ctx.evening:
        fitting += _localized(content.GREY_LIGHT, ctx.lang)
    if fitting and picker.every(WEATHER_LINE_EVERY_DAYS, "weather line"):
        return picker.pick(fitting, f"{name}.weather", every=WEATHER_LINE_EVERY_DAYS)
    return picker.pick(lines({"any", "early" if ctx.today.day <= 15 else "late"}), name)


def _also(ctx, lead_key, picker):
    """
    In the returning light, one more sign of it beside the lead - drawn from
    the strongest few, so the same one does not come along every day, and
    never about what the lead already tells of.
    """
    if ctx.phase != "returning_light":
        return None
    found = [(s, _backed(_localized(content.ALSO.get(s.key, {}), ctx.lang), s.data))
             for s in _signals(ctx)
             if SAME_TOPIC.get(s.key, s.key) != SAME_TOPIC.get(lead_key, lead_key)]
    found = [(s, templates) for s, templates in found if templates][:TOP_N]
    if not found:
        return None
    signal, templates = picker.rng(":also").choices(found, weights=[s.weight for s, _ in found])[0]
    return signal, picker.pick(templates, f"also.{signal.key}").format(**signal.data)


def _compose(ctx, picker):
    """
    The lead and its companion line, kept apart so the page can set them
    apart - and the signals the lead tells of.
    """
    lead = _select(ctx, picker)
    text = _lead(ctx, lead, picker)
    told = [lead] if text else []
    text = text or _lead(ctx, _season(ctx), picker)
    also = _also(ctx, lead.key, picker)
    if also:
        told.append(also[0])
        text = f"{text} {also[1]}"
    return text, _companion(ctx, lead, picker), told


def current_phase():
    """Where the year stands today - the page takes its colours from it."""
    return _phase(local_now().date())


# ===== Facts =====

def _sun_to_show(ctx):
    """
    The weather line under the message: sun, or nothing. Today's sun (after
    dusk tomorrow's) if there is some; otherwise the next sunny day in the
    forecast. Rain and grey are not news here.
    """
    outlook = ctx.outlook
    offset = 1 if outlook is not ctx.weather else 0
    hours, temp = outlook.get("sun_hours") or 0, outlook.get("temp_max")
    ahead = ctx.analysis.get("next_sunny_in_days")

    if outlook.get("is_sunny") or (hours >= 1 and ahead is None):
        return {"in_days": offset, "hours": max(1, round(hours)),
                "temp_max": f"{temp:.0f}°C" if temp is not None else None}
    if ahead is not None and ahead > offset:
        return {"in_days": ahead, "hours": max(1, round(ctx.analysis["next_sunny_hours"])),
                "day": _weekday_name(ctx.analysis["next_sunny_weekday"], ctx.lang)}
    return None


def _format_facts(ctx):
    """
    The figures under the message. Unmeasured values read "--".

    The gain on yesterday is only given while the days are gaining - in the
    returning light, once the day is longer than a week ago (from about
    25 December). The rest of the year it would mostly count losses, which
    is not what this app is for.
    """
    solar = ctx.solar
    gaining = ctx.phase == "returning_light" and solar.get("delta_weekly_sec", -1) >= 0
    gain = int(solar.get("delta_daily_sec", 0) // 60)
    return {
        "sunrise": _clock(solar.get("sunrise")),
        "sunset": _clock(solar.get("sunset")),
        # In the words the lines beside it use: "8 h 30 min" / "8 Std. 30 Min."
        "day_length": _span_text(int(solar["day_len_sec"] // 60), ctx.lang) if solar else "--",
        "gain_min": gain if gaining and gain >= 1 else None,
        "sun": _sun_to_show(ctx),
    }


def _curve(lat, lon, ctx):
    """The winter's light curve with what to say beside it; None when it is not shown."""
    curve = light_curve(lat, lon, ctx.today) if ctx.solar else None
    if not curve:
        return None
    gained = int(ctx.solar.get("delta_solstice_sec", 0) // 60)
    after = curve["days_to_turn"] < 0
    return {**curve, "gained": _span_text(gained, ctx.lang) if after and gained >= 1 else None}


def generate_uplift_data(lat, lon, lang="en", variant=0, forecast=None, pollen=None, seen=()):
    """
    Today's message and figures for one place; `forecast` and `pollen` as the
    browser got them, `seen` the topics of the message it showed last.
    """
    if lang not in ("en", "de"):
        lang = "en"

    now = local_now()
    today = now.date()
    picker = Picker(f"{lat:.2f}:{lon:.2f}", today, variant)
    solar = get_daylight_delta(lat, lon, today)
    evening = bool(solar) and now >= solar["dusk"]
    weather = fetch_daily_weather(lat, lon, sent=forecast) or {}

    # Only asked for on the rare days pollen may be mentioned at all.
    pollen_counts = {}
    if today.month in POLLEN_BY_MONTH and picker.every(POLLEN_EVERY_DAYS, "pollen"):
        pollen_counts = fetch_pollen(lat, lon, sent=pollen)

    ctx = _build_context(solar, weather, today, lang, customs=_in_customs_area(lat, lon),
                         pollen=pollen_counts, evening=evening, hour=now.hour, seen=seen)
    lead, companion, told = _compose(ctx, picker)
    facts = {**_format_facts(ctx), "curve": _curve(lat, lon, ctx)}
    if any("sun_hours" in s.data for s in told):
        facts["sun"] = None     # the message says it already
    return {
        "text": f"{lead} {companion}",
        "lead": lead,
        "companion": companion,
        "facts": facts,
        "topics": [s.key for s in told],
    }
