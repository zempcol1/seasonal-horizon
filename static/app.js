// ===== I18N LABELS =====
const i18n = {
    en: {
        locale: "en-GB",
        daylight: "Daylight",
        outside: "Outside",
        another: "Another thought",
        settings: "Settings",
        close: "Close",
        language: "Language",
        location: "Location",
        searchCity: "Search for a city",
        loading: "Reading the sky...",
        // One line under the card for each phase of the year.
        footer: {
            darkening: "The year is resting, and the turn is coming.",
            returning_light: "Your daily reminder that light always returns.",
            spring: "Everything that waited is growing again.",
            summer: "The long days are here. Enjoy them.",
            autumn: "The season of colour and harvest."
        },
        searching: "Searching...",
        noResults: "No cities found. Only places on Central European Time.",
        searchFailed: "Search failed. Try again.",
        connectionError: "Connection issue. Please refresh.",
        gain: minutes => `+${minutes} min`,
        sinceYesterday: "since yesterday",
        // The sun line: today, tomorrow, or the next sunny day by name.
        sun: (inDays, hours, day) => inDays === 0 ? `About ${hours} h of sun today`
            : inDays === 1 ? `About ${hours} h of sun tomorrow` : `Sun on ${day}, about ${hours} h`,
        upTo: temp => `, up to ${temp}`,
        // Beside the light curve.
        turnIn: days => days === 0 ? "The turn is today" : days === 1 ? "The turn is tomorrow" : `The turn in ${days} days`,
        gained: span => `+${span} since the turn`,
        turned: "The turn is behind you",
        spring: "Spring",
        curveLabel: "Day length from December to the March equinox, with today marked"
    },
    de: {
        locale: "de-CH",
        daylight: "Tageslicht",
        outside: "Draussen",
        another: "Ein anderer Gedanke",
        settings: "Einstellungen",
        close: "Schliessen",
        language: "Sprache",
        location: "Standort",
        searchCity: "Stadt suchen",
        loading: "Blick in den Himmel...",
        footer: {
            darkening: "Das Jahr ruht, und die Wende kommt.",
            returning_light: "Deine tägliche Erinnerung daran, dass das Licht immer wiederkehrt.",
            spring: "Alles, was gewartet hat, wächst wieder.",
            summer: "Die langen Tage sind da. Geniess sie.",
            autumn: "Die Zeit der Farben und der Ernte."
        },
        searching: "Suche...",
        noResults: "Keine Orte gefunden. Nur Orte mit mitteleuropäischer Zeit.",
        searchFailed: "Suche fehlgeschlagen. Nochmal versuchen.",
        connectionError: "Verbindungsproblem. Bitte neu laden.",
        gain: minutes => `+${minutes} Min.`,
        sinceYesterday: "seit gestern",
        sun: (inDays, hours, day) => inDays === 0 ? `Heute etwa ${hours} Std. Sonne`
            : inDays === 1 ? `Morgen etwa ${hours} Std. Sonne` : `Sonne am ${day}, etwa ${hours} Std.`,
        upTo: temp => `, bis ${temp}`,
        turnIn: days => days === 0 ? "Heute ist die Wende" : days === 1 ? "Wende morgen" : `Wende in ${days} Tagen`,
        gained: span => `+${span} seit der Wende`,
        turned: "Die Wende liegt hinter dir",
        spring: "Frühling",
        curveLabel: "Tageslänge von Dezember bis zur Tagundnachtgleiche im März, mit dem heutigen Tag"
    }
};

// ===== STATE =====
// Server-rendered defaults, so the client keeps no copy of its own.
const defaults = document.getElementById('app-config').dataset;

// The phase of the year depends only on the date, so the server sets it on <html>.
const phase = document.documentElement.dataset.phase;

const state = {
    city: localStorage.getItem('sh_city') || defaults.city,
    lat: parseFloat(localStorage.getItem('sh_lat')) || parseFloat(defaults.lat),
    lon: parseFloat(localStorage.getItem('sh_lon')) || parseFloat(defaults.lon),
    lang: localStorage.getItem('sh_lang') || detectLanguage(),
    // 0 is today's message, the same all day; the button counts up.
    variant: 0
};

let dataController = null;
let fetchedAt = 0;
let shownKey = null;     // whose message is on the card, see messageKey
let upstream = null;     // forecast and pollen as Open-Meteo gave them
let searchController = null;
let searchTimer = null;
let searchRequestId = 0;

const $ = id => document.getElementById(id);
const labelsFor = () => i18n[state.lang] || i18n.en;

// ===== INIT =====
function detectLanguage() {
    const browserLang = navigator.language || navigator.userLanguage || 'en';
    return browserLang.startsWith('de') ? 'de' : 'en';
}

function init() {
    // The status bar on phones takes the top colour of the season's sky.
    const top = getComputedStyle(document.documentElement).getPropertyValue('--top').trim();
    if (top) document.querySelector('meta[name="theme-color"]').content = top;

    $('location-label').textContent = state.city;
    document.documentElement.lang = state.lang;
    applyLabels();
    restoreMessage();
    fetchData();
}

function applyLabels() {
    const labels = labelsFor();

    document.querySelectorAll('[data-i18n]').forEach(el => {
        const text = labels[el.getAttribute('data-i18n')];
        if (typeof text === 'string') el.textContent = text;
    });
    document.querySelectorAll('[data-i18n-label]').forEach(el => {
        el.setAttribute('aria-label', labels[el.getAttribute('data-i18n-label')]);
    });

    $('date-label').textContent = new Intl.DateTimeFormat(labels.locale,
        { weekday: 'short', day: 'numeric', month: 'long' }).format(new Date());
    $('footer-text').textContent = labels.footer[phase] || labels.footer.returning_light;
    $('loader-text').textContent = labels.loading;
    $('city-input').placeholder = labels.searchCity;
    document.querySelectorAll('[data-lang]').forEach(btn => {
        btn.setAttribute('aria-pressed', btn.dataset.lang === state.lang);
    });
}

function changeLanguage(lang) {
    state.lang = lang;
    localStorage.setItem('sh_lang', lang);
    document.documentElement.lang = lang;
    applyLabels();
    fetchData();
}

// ===== DATA FETCHING =====
const today = () => new Date().toDateString();

// What a message belongs to: a place, a language and a day.
const messageKey = () =>
    [defaults.version, state.lat, state.lon, state.lang, today()].join('|');

// The message holds all day, so one already seen today is there at once;
// fetchData then looks whether anything changed.
function restoreMessage() {
    try {
        const saved = JSON.parse(localStorage.getItem('sh_today'));
        if (saved && saved.key === messageKey()) showData(saved.data);
    } catch (e) {
        console.error('Saved message unreadable:', e);
    }
}

// What the last message was about, so the next day's can be about something
// else. Within a day it stays the same, or asking again would change the message.
function lastTopics() {
    try {
        const saved = JSON.parse(localStorage.getItem('sh_topics')) || {};
        return (saved.day === today() ? saved.before : saved.topics) || [];
    } catch (e) {
        return [];
    }
}

// While today's message for this place is on the card it stays there until the
// new one arrives. `another` asks for a different thought: the message fades,
// and the forecast is not fetched again.
async function fetchData({ another = false } = {}) {
    if (dataController) dataController.abort();
    dataController = new AbortController();
    const { signal } = dataController;

    const message = $('message');
    const keep = shownKey === messageKey();

    if (another) {
        message.classList.add('fading');
    } else if (!keep) {
        $('loader').classList.remove('hidden');
        $('content').classList.add('hidden');
    }
    $('another-btn').disabled = another || !keep;

    try {
        if (!another || !upstream) upstream = await fetchUpstream(signal);
        const seen = lastTopics();
        const res = await fetch(`/api/uplift?lang=${state.lang}&v=${state.variant}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ lat: state.lat, lon: state.lon, seen, ...upstream }),
            signal
        });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();

        fetchedAt = Date.now();
        if (!state.variant) {
            localStorage.setItem('sh_today', JSON.stringify({ key: messageKey(), data }));
            localStorage.setItem('sh_topics', JSON.stringify({ day: today(), before: seen, topics: data.topics }));
        }
        // On the home screen a page stays open for days, and sw.js opens it from
        // a saved copy. When its colours, icon and code have moved on it starts
        // over - once for each change, so it cannot go round in circles.
        const current = `${data.phase} ${data.version}`;
        if (current !== `${phase} ${defaults.version}` && sessionStorage.getItem('sh_reloaded') !== current) {
            sessionStorage.setItem('sh_reloaded', current);
            if (window.caches) await caches.delete('seasonal-horizon');     // the copy in sw.js
            location.reload();
            return;
        }
        if (keep && !another && data.lead !== $('lead').textContent) {
            message.classList.add('fading');
            await new Promise(done => setTimeout(done, 250));
            if (signal.aborted) return;
        }
        showData(data);
    } catch (e) {
        if (signal.aborted) return;
        console.error('Fetch error:', e);
        fetchedAt = 0;      // ask again at the next chance
        // Without a connection today's message still holds.
        if (another || !keep) {
            shownKey = null;
            showMessage(labelsFor().connectionError, '');
        }
        revealCard();
    }
}

function showData(data) {
    showMessage(data.lead, data.companion);
    showFacts(data.facts, labelsFor());
    shownKey = messageKey();
    revealCard();
}

function revealCard() {
    $('another-btn').disabled = false;
    $('message').classList.remove('fading');
    $('loader').classList.add('hidden');
    $('content').classList.remove('hidden');
}

// Open-Meteo limits calls per IP, and the server shares its IP with many
// others, so the browser asks itself. In the pollen months pollen comes along
// every time: the server only needs it on a few days, which the browser
// cannot know. In the other months the page has no address for it.
async function fetchUpstream(signal) {
    const place = `&latitude=${state.lat}&longitude=${state.lon}`;
    const [forecast, pollen] = await Promise.all([
        fetchJson(defaults.forecastUrl + place, signal),
        defaults.pollenUrl ? fetchJson(defaults.pollenUrl + place, signal) : null
    ]);
    return { forecast, pollen };
}

// Null if it fails or takes over four seconds; the server then asks on its own.
// Not AbortSignal.any, which iPhones only know from iOS 17.4.
async function fetchJson(url, signal) {
    const own = new AbortController();
    const stop = () => own.abort();
    const timer = setTimeout(stop, 4000);
    signal.addEventListener('abort', stop);
    try {
        const res = await fetch(url, { signal: own.signal });
        return res.ok ? await res.json() : null;
    } catch (e) {
        if (signal.aborted) throw e;
        return null;
    } finally {
        clearTimeout(timer);
        signal.removeEventListener('abort', stop);
    }
}

function showMessage(lead, companion) {
    $('lead').textContent = lead;
    $('companion').textContent = companion;
    $('companion-box').classList.toggle('hidden', !companion);
}

function showFacts(facts, labels) {
    // Sunrise to sunset and how long that is; the gain on yesterday joins
    // only while the days are gaining. No-break spaces keep each part whole,
    // so a narrow phone breaks the line at a dot and not inside "30 Min.".
    const whole = text => text.replace(/ /g, '\u00a0');
    const gain = facts.gain_min;
    $('f-day').textContent = [`${facts.sunrise}\u00a0–\u00a0${facts.sunset}`, whole(facts.day_length)].join('\u00a0· ')
        + (gain ? '\u00a0· ' : '');
    $('f-gain').textContent = gain ? whole(labels.gain(gain)) : '';
    $('f-gain').title = gain ? labels.sinceYesterday : '';

    // Sun today, or the next sunny day; otherwise the line stays away.
    const sun = facts.sun;
    $('sun-line').classList.toggle('hidden', !sun);
    if (sun) {
        $('f-sun').textContent = labels.sun(sun.in_days, sun.hours, sun.day)
            + (sun.temp_max ? labels.upTo(sun.temp_max) : '');
    }

    showCurve(facts.curve, labels);
}

// The winter's light curve. The server sends points from 0 to 1; x runs from
// 1 December to the March equinox, y from the shortest day up to the equinox.
function showCurve(curve, labels) {
    $('curve').classList.toggle('hidden', !curve);
    if (!curve) return;

    const WIDTH = 300, BASE = 58, RISE = 50;
    const px = x => (x * WIDTH).toFixed(1);
    const py = y => (BASE - y * RISE).toFixed(1);
    const line = points => 'M' + points.map(([x, y]) => `${px(x)} ${py(y)}`).join(' L');

    const [todayX, todayY] = curve.today;
    const past = curve.points.filter(([x]) => x < todayX).concat([curve.today]);
    $('curve-svg').innerHTML =
        `<path class="curve-area" d="${line(past)} L${px(todayX)} ${BASE + 4} L0 ${BASE + 4} Z"/>` +
        `<path class="curve-ahead" d="${line(curve.points)}"/>` +
        `<path class="curve-past" d="${line(past)}"/>` +
        `<circle class="curve-turn" cx="${px(curve.turn[0])}" cy="${py(curve.turn[1])}" r="3"/>` +
        `<circle class="curve-today" cx="${px(todayX)}" cy="${py(todayY)}" r="5.5"/>`;

    // Under the line: the months where they begin, and spring where it ends.
    const month = new Intl.DateTimeFormat(labels.locale, { month: 'short' });
    const names = curve.months.map(([x, number]) => {
        const name = document.createElement('span');
        name.textContent = month.format(new Date(2001, number - 1, 1));
        name.style.left = `${x * 100}%`;
        return name;
    });
    const spring = document.createElement('span');
    spring.textContent = labels.spring;
    spring.style.right = '0';
    $('curve-axis').replaceChildren(...names, spring);

    const toTurn = curve.days_to_turn;
    const note = toTurn >= 0 ? labels.turnIn(toTurn) : curve.gained ? labels.gained(curve.gained) : labels.turned;
    $('curve-note').textContent = note;
    $('curve-note').classList.toggle('positive', toTurn < 0 && !!curve.gained);
    $('curve-svg').setAttribute('aria-label', `${labels.curveLabel}. ${note}`);
}

function anotherMessage() {
    state.variant++;
    fetchData({ another: true });
}

// ===== SETTINGS =====
function openSettings() {
    $('overlay').classList.remove('hidden');
    $('city-input').value = '';
    $('city-results').innerHTML = '';
    $('current-loc').textContent = state.city;
    // Not on phones: the keyboard would open just to change the language.
    if (matchMedia('(pointer: fine)').matches) $('city-input').focus();
}

function closeSettings() {
    if (searchController) {
        searchController.abort();
        searchController = null;
    }
    clearTimeout(searchTimer);
    // Let the iPhone keyboard close before its field disappears.
    $('city-input').blur();
    $('overlay').classList.add('hidden');
}

function handleOverlayClick(e) {
    if (e.target.id === 'overlay') closeSettings();
}

document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !$('overlay').classList.contains('hidden')) closeSettings();
});

// ===== CITY SEARCH =====
$('city-input').addEventListener('input', function() {
    const query = this.value.trim();
    clearTimeout(searchTimer);

    if (searchController) {
        searchController.abort();
        searchController = null;
    }

    if (query.length < 2) {
        $('city-results').innerHTML = '';
        return;
    }

    searchTimer = setTimeout(() => searchCity(query), 300);
});

function listNote(list, className, text) {
    const li = document.createElement('li');
    li.className = className;
    li.textContent = text;
    list.replaceChildren(li);
}

async function searchCity(q) {
    const list = $('city-results');
    const labels = labelsFor();
    const requestId = ++searchRequestId;

    searchController = new AbortController();
    listNote(list, 'searching', labels.searching);

    try {
        const res = await fetch(`/api/search?q=${encodeURIComponent(q)}&lang=${state.lang}`, {
            signal: searchController.signal
        });

        if (requestId !== searchRequestId) return;
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        if (requestId !== searchRequestId) return;

        if (data.length === 0) {
            listNote(list, 'no-results', labels.noResults);
            return;
        }

        list.innerHTML = '';
        data.forEach(city => {
            const li = document.createElement('li');
            li.textContent = [city.name, city.admin1, city.country].filter(Boolean).join(', ');
            // Reachable by keyboard as well: Tab to it, Enter to choose.
            li.tabIndex = 0;
            const choose = () => selectCity(city.name, city.latitude, city.longitude, city.country);
            li.addEventListener('click', choose);
            li.addEventListener('keydown', e => { if (e.key === 'Enter') choose(); });
            list.appendChild(li);
        });
    } catch (e) {
        if (e.name !== 'AbortError' && requestId === searchRequestId) {
            listNote(list, 'error', labels.searchFailed);
        }
    }
}

function selectCity(name, lat, lon, country) {
    const fullName = country ? `${name}, ${country}` : name;

    state.city = fullName;
    state.lat = lat;
    state.lon = lon;
    state.variant = 0;

    localStorage.setItem('sh_city', fullName);
    localStorage.setItem('sh_lat', String(lat));
    localStorage.setItem('sh_lon', String(lon));

    $('location-label').textContent = fullName;
    closeSettings();
    fetchData();
}

// A page left open - on the home screen it stays open for days - asks again
// when it comes back into view, so it never shows this morning's message at
// night or yesterday's today.
const STALE_AFTER_MS = 30 * 60 * 1000;
function refreshIfStale() {
    if (document.hidden || Date.now() - fetchedAt < STALE_AFTER_MS) return;
    state.variant = 0;
    applyLabels();
    fetchData();
}
document.addEventListener('visibilitychange', refreshIfStale);
window.addEventListener('online', refreshIfStale);

// ===== START =====
init();
