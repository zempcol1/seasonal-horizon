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
- No accounts; place and language are saved in the browser, not on the server.

## Run locally

```bash
pip install -r requirements-dev.txt
python app.py        # http://localhost:8080
pytest
```

Texts live in `services/uplift_content.py`, the rules that choose them in `services/uplift_engine.py`, settings in `config.py`.

## Changelog

- **v0.7.3** - After the solstice the app counts the darkest days already behind you: three on 23 December, a week by Christmas, a month in early January. Today's message is there at once when the app is opened again, and stays when the connection fails; a much smaller forecast; an open page follows the change of season; the returning light in snow, blue and gold
- **v0.7.1** - On grey winter days a line now and then on how much brighter it is outside than in; the sun line stays away when the message already tells of the sun; a line icon beside the title for each phase of the year
- **v0.7** - A calmer card: the message leads, and under it at most one picture of the day - in winter a curve of the day length from December to the spring equinox with today on it. Sunrise, sunset and the sun to look forward to take one quiet line each; warm paper, line icons
- **v0.6.9** - About 60 new nature lines for December to March in the lowland, some for grey, wet and cold days; sunset and sunrise milestones only from two weeks ahead; browsers fetch new files after an update
- **v0.6.8** - The browser fetches forecast and pollen itself; the server's shared IP kept hitting Open-Meteo's limit
- **v0.6.7** - All texts reviewed, German smoothed out, about 65 new lines; a slowly drifting glow in the background
- **v0.6.6** - In the returning light the message takes one more sign of the light along
- **v0.6.5** - The days after the solstice get their own news; fonts served locally; a service outage no longer slows every visit
- **v0.6.4** - After dusk the message looks ahead: today's weather steps back, tomorrow's is shown; about 90 more lines for the cold months
- **v0.6.3** - More to say before the solstice: first frost and snow, mild and rainy days, the days standing almost still in December
- **v0.6.2** - City search limited to Central European Time; no losses shown in the days after the solstice
- **v0.6.1** - Made for the iPhone home screen: seasonal icon, no white bar, settings that stay put
- **v0.6** - Rebuilt around what is good about today: light calculated, weather from sunshine hours, nature by region and weather, seasonal look
- **v0.5** - Winter leads with the returning light
- **v0.4** - English and German, rate limiting
- **v0.3** - Forecast narratives
- **v0.2** - Location selection
- **v0.1** - Initial release
