# Seasonal Horizon

A small web app that finds what is good about the season you are in. Its heart is the stretch from the winter solstice to spring: when the cold, grey and dark start to weigh, it collects the evidence that the sun is still there and the light is coming back.

<img src="docs/screenshot.png" width="320" alt="Seasonal Horizon on a December day in Zürich: the message of the day, a line from nature and the daylight curve">

Tuned for Central and Western Europe (Switzerland, Germany, Austria, the Benelux, northern France and Italy).

## How it works

- One short message a day: a true, good thing about today, plus a line from nature. The same all day for one place; "Another thought" asks for a different one. After dusk it looks ahead to tomorrow.
- From two weeks before the solstice to the March equinox a small curve shows where today stands between the shortest day and spring.
- Light is calculated (minutes gained, later sunsets, the sun higher at noon); weather comes from Open-Meteo's sunshine hours; nature lines follow month, region (lowland or alpine) and weather.
- The year has five phases, each with its own tone and look: the darkening (November to the solstice), the returning light (solstice to the March equinox, the fullest one), spring, summer and autumn.
- Nothing is stated that was not measured, and shrinking days are never the topic.
- English and German (Swiss spelling). Any city on Central European Time can be picked.
- No accounts; place, language and the last message are saved in the browser, not on the server.

## Run locally

```bash
pip install -r requirements-dev.txt
python app.py        # http://localhost:8080
pytest
```

Texts live in `services/uplift_content.py`, the rules that choose them in `services/uplift_engine.py`, settings in `config.py`.

What changed in each version is in the [changelog](CHANGELOG.md).
