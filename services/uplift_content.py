"""
Text library for Seasonal Horizon, in English and German.

A message is a lead plus a companion line. The lead comes from SIGNALS (one
pool per signal in uplift_engine, some with variants like "snow.alpine") or,
when nothing stands out, from PHASES - after dusk in the cold phases from
EVENINGS. The companion comes from NATURE or, on a sunny winter day,
SUN_ENJOYMENT; on a grey winter day the lines of GREY_LIGHT join NATURE.

How these are written:

- Calm and concrete. Something you could notice, not something to feel.
- At most two sentences. No exclamation marks, no "you've got this".
- True for the region, in an ordinary year. Where timing varies, hedge
  ("around now", "often") rather than claim a date.
- Never dwell on the dark or the shrinking days. Shrinking daylight has no
  pool on purpose.
- German uses Swiss spelling: ss, never the sharp s. A Helvetism where it
  fits (innert, Velo, Beiz), but readable in Germany and Austria too.
- Each signal pool may only use the placeholders its signal provides; the
  tests check this.
"""

WEEKDAYS = {
    "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
           "Saturday", "Sunday"],
    "de": ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag",
           "Samstag", "Sonntag"],
}

MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"],
    "de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
           "August", "September", "Oktober", "November", "Dezember"],
}


# ===== Phases of the year =====
#
# The fallback lead, used when no signal is stronger. No figures, so they
# hold on any day of their phase.

PHASES = {
    "darkening": {
        "en": [
            "This is the quiet end of the year. Candles, warm kitchens, early evenings - it has its own kind of comfort.",
            "When the sun comes out now, it is low and golden. Even ordinary streets look painted then.",
            "The year is slowing down, and so may you.",
            "Dark evenings are made for the things summer never leaves room for: long dinners, books, a proper conversation.",
            "Bare trees let the low sun through. Rooms and paths that lay in shade all summer get light now.",
            "The shortest day is not far off. After it, the days grow longer again.",
            "Lit windows on a dark street are one of the best things about this time of year.",
            "Soup season, blanket season, early-to-bed season. Not every season has to be about doing more.",
            "The low sun throws long shadows even at noon. Everything looks sculpted in it.",
            "The sun stands low enough now to shine right to the back of a room. In summer it never gets that far.",
            "This is the time of year for the oven: baked apples, roast chestnuts, anything that warms the kitchen.",
            "Early dusk makes a short walk feel like an outing. The air is cold, and the lights are on by the time you turn back.",
            "Tea tastes better at this time of year. So does anything eaten by lamplight.",
            "The trees have put everything away for the winter. Resting is part of how they grow.",
            "There is nothing to catch up on outside right now. The season is asking for less.",
            "Lighting a candle at five in the afternoon: in June nobody would think of it, now it is just right.",
            "Wool, wood smoke, roasted chestnuts: the season has its own smells, and they are good ones.",
        ],
        "de": [
            "Das ist das stille Ende des Jahres. Kerzen, warme Küchen, frühe Abende - das hat seine eigene Gemütlichkeit.",
            "Wenn jetzt die Sonne scheint, steht sie tief und golden. Selbst gewöhnliche Strassen sehen dann aus wie gemalt.",
            "Das Jahr wird langsamer, und du darfst es auch.",
            "An dunklen Abenden ist Platz für alles, was im Sommer liegen bleibt: lange Essen, Bücher, ein richtiges Gespräch.",
            "Kahle Bäume lassen die tiefe Sonne durch. Zimmer und Wege, die den ganzen Sommer im Schatten lagen, bekommen jetzt Licht.",
            "Der kürzeste Tag ist nicht mehr weit. Danach werden die Tage wieder länger.",
            "Erleuchtete Fenster in einer dunklen Strasse gehören zum Schönsten an dieser Jahreszeit.",
            "Suppenzeit, Deckenzeit, Früh-ins-Bett-Zeit. Nicht jede Jahreszeit ist zum Anpacken da.",
            "Die tiefe Sonne wirft selbst mittags lange Schatten. Alles wirkt darin wie gemeisselt.",
            "Die Sonne steht jetzt tief genug, um bis hinten ins Zimmer zu scheinen. Im Sommer kommt sie nie so weit.",
            "Jetzt ist die Zeit für den Ofen: Bratäpfel, heisse Marroni, alles, was die Küche wärmt.",
            "Die frühe Dämmerung macht aus einem kurzen Spaziergang einen Ausflug. Die Luft ist kalt, und wenn du umkehrst, brennen schon die Lichter.",
            "Tee schmeckt um diese Jahreszeit besser. Alles, was man bei Lampenlicht isst, auch.",
            "Die Bäume haben für den Winter alles weggeräumt. Auch Ruhen gehört zum Wachsen.",
            "Draussen gibt es gerade nichts nachzuholen. Die Jahreszeit verlangt weniger.",
            "Um fünf Uhr nachmittags eine Kerze anzünden: Im Juni käme niemand darauf, jetzt passt es genau.",
            "Wolle, Holzrauch, heisse Marroni: Die Jahreszeit hat ihre eigenen Gerüche, und es sind gute.",
        ],
    },
    "returning_light": {
        "en": [
            "The cold may stay a while yet. The light is already on its way to spring.",
            "Winter is still here, but the light grows every day. The light is the one that wins.",
            "Even if nothing about today feels like spring: it is on its way.",
            "These weeks ask for patience. It has paid off every year so far.",
            "For many people these are the hardest weeks of the year. They are also the weeks when every day gets longer.",
            "Many birds can tell from the longer days that spring is coming. Some of them are already singing.",
            "The year has turned. From here until June, every day adds a little light.",
            "It still gets dark early, but already later than in mid-December.",
            "Even a grey day is a little longer now than the grey day before it.",
            "You are in the half of the year when the days grow longer. That is good to know, on a dull day too.",
            "Every day now is a little longer than the one before. Few things are as reliable as that.",
            "The weather still belongs to winter. The light already belongs to spring.",
            "The darkest day of the winter is behind you. Spring gets closer every week.",
            "Seed packets in the shops, the first garden catalogues in the post: the year is already planning its spring.",
        ],
        "de": [
            "Die Kälte bleibt vielleicht noch eine Weile. Das Licht ist schon unterwegs zum Frühling.",
            "Der Winter ist noch da, aber das Licht nimmt jeden Tag zu. Gewinnen wird das Licht.",
            "Auch wenn sich heute nichts nach Frühling anfühlt: Er ist unterwegs.",
            "Diese Wochen brauchen Geduld. Sie hat sich noch jedes Jahr gelohnt.",
            "Für viele sind das die härtesten Wochen des Jahres. Es sind auch die Wochen, in denen jeder Tag länger wird.",
            "Viele Vögel merken an den längeren Tagen, dass der Frühling kommt. Einige singen schon.",
            "Das Jahr hat gewendet. Von hier bis in den Juni kommt jeden Tag etwas Licht dazu.",
            "Es wird noch früh dunkel, aber schon später als Mitte Dezember.",
            "Auch ein grauer Tag ist jetzt ein bisschen länger als der graue Tag davor.",
            "Du bist jetzt in der Jahreshälfte, in der die Tage länger werden. Das ist auch an einem trüben Tag gut zu wissen.",
            "Jeder Tag ist jetzt ein bisschen länger als der davor. Auf wenig kann man sich so verlassen.",
            "Das Wetter gehört noch dem Winter, das Licht schon dem Frühling.",
            "Der dunkelste Tag des Winters liegt hinter dir. Mit jeder Woche rückt der Frühling näher.",
            "Saatgut in den Läden, die ersten Gartenkataloge im Briefkasten: Das Jahr plant schon seinen Frühling.",
        ],
    },
    "spring": {
        "en": [
            "The bright half of the year has begun. Days now outlast nights.",
            "Spring is the exhale after winter. Everything that waited is moving again.",
            "The evenings are long enough again to do something with them.",
            "This is the season of first times: the first meal outside, the first short sleeves, the first swifts.",
            "Green arrives fast now. Look closely at a hedge and it is different from last week.",
            "The light is generous now, and it is still growing.",
            "Windows open again. The air smells of wet earth and new green.",
            "The evenings are getting warm enough to stay out in. After work, the day starts a second time.",
            "Birdsong starts before you are awake now, and keeps going after you are home.",
            "Everything is in a hurry this time of year. It is worth slowing down to watch it.",
            "Cafés put their chairs back out. From now on you can sit outside again.",
            "Wild garlic, then asparagus, then strawberries: at the market you can watch spring move along.",
        ],
        "de": [
            "Die helle Jahreshälfte hat begonnen. Die Tage sind jetzt länger als die Nächte.",
            "Im Frühling atmet alles auf. Was im Winter gewartet hat, kommt wieder in Bewegung.",
            "Die Abende sind wieder lang genug, um etwas mit ihnen anzufangen.",
            "Das ist die Zeit der ersten Male: das erste Essen draussen, die ersten kurzen Ärmel, die ersten Mauersegler.",
            "Das Grün kommt jetzt schnell. Schau eine Hecke genau an - sie ist anders als letzte Woche.",
            "Das Licht ist jetzt grosszügig, und es wächst noch.",
            "Die Fenster gehen wieder auf. Die Luft riecht nach feuchter Erde und frischem Grün.",
            "Die Abende werden warm genug, um draussen zu bleiben. Nach Feierabend fängt der Tag noch einmal an.",
            "Der Vogelgesang beginnt jetzt, bevor du wach bist, und ist noch nicht vorbei, wenn du heimkommst.",
            "Alles hat es eilig um diese Jahreszeit. Es lohnt sich, langsamer zu werden und zuzuschauen.",
            "Die Cafés stellen ihre Stühle wieder hinaus. Von jetzt an kann man wieder draussen sitzen.",
            "Bärlauch, dann Spargel, dann Erdbeeren: Auf dem Markt kann man zuschauen, wie der Frühling vorankommt.",
        ],
    },
    "summer": {
        "en": [
            "Long days, long evenings: in summer you are allowed to forget the time.",
            "Summer is the season of being outside without planning it.",
            "Warm evenings, late light, nowhere to be. A summer day needs no more than that.",
            "In summer there is so much light that you can afford to waste some.",
            "Summer evenings turn golden in their last hour. It is the best hour of the day.",
            "Fruit is ripening, the water is warm, and the evenings belong to you.",
            "No need to hurry: even after dinner it is still light enough for a walk.",
            "The lakes and rivers are warm enough now. Summer is best taken with a swim.",
            "First cherries, then apricots, then plums - summer arrives on the market stalls in waves.",
            "Warm nights, open windows, late voices in the street. Summer sounds different.",
            "Balcony, garden, park bench: in summer every home has one room more.",
        ],
        "de": [
            "Lange Tage, lange Abende: Im Sommer darf man die Zeit vergessen.",
            "Der Sommer ist die Jahreszeit, in der man draussen ist, ohne es zu planen.",
            "Warme Abende, spätes Licht, nirgendwo hinmüssen. Mehr braucht ein Sommertag nicht.",
            "Im Sommer ist so viel Licht da, dass man ruhig etwas davon verschwenden kann.",
            "Sommerabende werden in ihrer letzten Stunde golden. Es ist die schönste Stunde des Tages.",
            "Das Obst reift, das Wasser ist warm, und die Abende gehören dir.",
            "Kein Grund zur Eile: Auch nach dem Abendessen ist es noch hell genug für einen Spaziergang.",
            "Seen und Flüsse sind jetzt warm genug. Zum Sommer gehört der Sprung ins Wasser.",
            "Zuerst Kirschen, dann Aprikosen, dann Zwetschgen - der Sommer kommt in Wellen auf die Marktstände.",
            "Warme Nächte, offene Fenster, späte Stimmen auf der Strasse. Der Sommer klingt anders.",
            "Balkon, Garten, Parkbank: Im Sommer hat jede Wohnung ein Zimmer mehr.",
        ],
    },
    "autumn": {
        "en": [
            "Autumn light is low and warm. It makes everything look like a photograph.",
            "This is harvest time - apples, pears, grapes, the first chestnuts.",
            "The colours are turning. For a few weeks the woods are the brightest thing around.",
            "Crisp mornings and soft afternoons. Autumn does both on the same day.",
            "Clear autumn days have a sharpness summer never manages. Far hills look close enough to touch.",
            "It is the season for long walks and a warm kitchen to come back to.",
            "Autumn mornings often start in mist and end in clear sun.",
            "The air has that clean, cool smell now. For many people autumn is the best season for walking.",
            "The grapes are being picked on the slopes, and the new wine is in the village inns.",
            "The chestnut stands are coming back to the street corners. You can smell them a street away.",
            "Pumpkins on doorsteps, fresh cider in the cellars, the first fire in the stove. Autumn is generous.",
            "The favourite jumper comes back out of the wardrobe. That is one of the good things about autumn.",
        ],
        "de": [
            "Das Herbstlicht steht tief und warm. Alles sieht darin aus wie ein Foto.",
            "Es ist Erntezeit - Äpfel, Birnen, Trauben, die ersten Marroni.",
            "Die Farben wechseln. Für ein paar Wochen sind die Wälder das Leuchtendste weit und breit.",
            "Frische Morgen und milde Nachmittage. Der Herbst kann beides am selben Tag.",
            "Klare Herbsttage haben eine Schärfe, die der Sommer nie schafft. Ferne Hügel wirken zum Greifen nah.",
            "Es ist die Zeit für lange Spaziergänge und eine warme Küche zum Heimkommen.",
            "Herbstmorgen beginnen oft im Nebel und enden in klarer Sonne.",
            "Die Luft riecht jetzt klar und kühl. Für viele ist der Herbst die schönste Wanderzeit.",
            "An den Hängen ist Weinlese, und in den Beizen gibt es Sauser, den ersten jungen Wein.",
            "Die Marronistände kommen zurück an die Strassenecken. Man riecht sie schon eine Strasse vorher.",
            "Kürbisse vor den Türen, Süssmost in den Kellern, das erste Feuer im Ofen. Der Herbst ist grosszügig.",
            "Der Lieblingspullover kommt wieder aus dem Schrank. Auch das ist schön am Herbst.",
        ],
    },
}


# ===== Signals =====
#
# One pool per signal, keyed like the signal, plus variants after a dot.
# The placeholders each pool may use are listed above it.

SIGNALS = {
    # -- light ----------------------------------------------------------------

    # (none)
    "turning_day": {
        "en": [
            "Today is the shortest day of the year. From tomorrow, every day is a little longer than the one before.",
            "The solstice is today. The days get no shorter than this, and from tomorrow they grow.",
            "Shortest day today. This winter does not get any darker.",
            "The darkest day of the year is today. It is also the last day the darkness grows.",
            "Solstice. From here every day brings a little more light, for the next six months.",
            "Solstice. Today the noon sun stands lower than on any other day, and from tomorrow it climbs again.",
            "Tonight is the longest night of the year. A good one for going to bed early - from tomorrow the days grow again.",
        ],
        "de": [
            "Heute ist der kürzeste Tag des Jahres. Ab morgen ist jeder Tag ein wenig länger als der davor.",
            "Heute ist Sonnenwende. Kürzer werden die Tage nicht mehr, ab morgen wachsen sie.",
            "Kürzester Tag heute. Dunkler wird es in diesem Winter nicht mehr.",
            "Heute ist der dunkelste Tag des Jahres. Und der letzte, an dem die Dunkelheit wächst.",
            "Sonnenwende. Ab jetzt bringt jeder Tag etwas mehr Licht, ein halbes Jahr lang.",
            "Sonnenwende. Heute steht die Mittagssonne so tief wie an keinem anderen Tag, und ab morgen steigt sie wieder.",
            "Vor dir liegt die längste Nacht des Jahres. Eine gute, um früh ins Bett zu gehen - ab morgen wachsen die Tage wieder.",
        ],
    },

    # (none)
    "equinox_day": {
        "en": [
            "Today is the equinox. The bright half of the year begins.",
            "Equinox. The day has caught up with the night, and from now on it is the longer of the two.",
            "Spring begins today, by the calendar too. Until September the days are now longer than the nights.",
            "Halfway between the shortest and the longest day of the year. The dark half is behind you.",
            "Day and night are about equal today. In December the night was about twice as long as the day.",
        ],
        "de": [
            "Heute ist Tagundnachtgleiche. Damit beginnt die helle Hälfte des Jahres.",
            "Tagundnachtgleiche. Der Tag hat die Nacht eingeholt und ist ab jetzt der längere von beiden.",
            "Heute beginnt der Frühling auch im Kalender. Bis in den September sind die Tage jetzt länger als die Nächte.",
            "Halbzeit zwischen dem kürzesten und dem längsten Tag des Jahres. Die dunkle Hälfte liegt hinter dir.",
            "Tag und Nacht sind heute etwa gleich lang. Im Dezember war die Nacht noch rund doppelt so lang wie der Tag.",
        ],
    },

    # {hours_gained}
    "lichtmess": {
        "en": [
            "Candlemas. The old saying goes that by today the day is an hour longer - and it holds: {hours_gained} since the solstice.",
            "2 February, Lichtmess. The farmers' rule says an hour of light has come back. It is right: {hours_gained} more.",
            "Today is Candlemas, the old halfway mark of winter. Since the solstice the day has grown by {hours_gained}.",
        ],
        "de": [
            "Lichtmess. «An Lichtmess ist der Tag eine Stunde länger», heisst es - und es stimmt: {hours_gained} seit der Sonnenwende.",
            "2. Februar, Lichtmess. Die Bauernregel sagt, eine Stunde Licht sei zurück. Das stimmt: Es sind {hours_gained} mehr.",
            "Heute ist Lichtmess, die alte Wintermitte. Seit der Sonnenwende ist der Tag um {hours_gained} gewachsen.",
        ],
    },

    # {days_to_solstice} {when} {days}
    "solstice_countdown": {
        "en": [
            "{days_to_solstice} {days} to the solstice. After that, the light starts coming back.",
            "The turn is close: {days_to_solstice} more {days}, and the days grow longer again.",
            "Only {days_to_solstice} {days} until the shortest day. Everything after it is a gain.",
            "The midday sun is at its lowest {when}. After that it climbs until June.",
            "The shortest day is {when}. After that, every day is a little longer.",
            "{days_to_solstice} more {days}, and then the light starts to grow.",
            "{days_to_solstice} {days} to the solstice. The days will not get much shorter than today.",
        ],
        "de": [
            "Noch {days_to_solstice} {days} bis zur Sonnenwende. Danach kommt das Licht zurück.",
            "Die Wende ist nah: noch {days_to_solstice} {days}, dann werden die Tage wieder länger.",
            "Nur noch {days_to_solstice} {days} bis zum kürzesten Tag. Alles danach ist Gewinn.",
            "Die Mittagssonne steht {when} am tiefsten. Danach steigt sie bis in den Juni.",
            "Der kürzeste Tag ist {when}. Danach wird jeder Tag ein wenig länger.",
            "Noch {days_to_solstice} {days}, dann geht es mit dem Licht aufwärts.",
            "Noch {days_to_solstice} {days} bis zur Sonnenwende. Viel kürzer als heute wird der Tag nicht mehr.",
        ],
    },

    # {days_to_equinox} {when} {days}
    "equinox_countdown": {
        "en": [
            "{days_to_equinox} {days} to the equinox. Then the bright half of the year begins.",
            "By the calendar too, spring begins {when}.",
            "The equinox is {when}. This is the time of year when the days grow fastest.",
            "{days_to_equinox} more {days}, and the dark half of the year is over.",
        ],
        "de": [
            "Noch {days_to_equinox} {days} bis zur Tagundnachtgleiche. Dann beginnt die helle Jahreshälfte.",
            "Der Frühling beginnt {when} auch im Kalender.",
            "Die Tagundnachtgleiche ist {when}. Um diese Zeit wachsen die Tage am schnellsten.",
            "Noch {days_to_equinox} {days}, dann ist die dunkle Hälfte des Jahres vorbei.",
        ],
    },

    # {days_since} {days} {sunset_later} {minutes}
    "turned": {
        "en": [
            "The solstice is over. The day grows only a little for now; by the end of January it is about three minutes a day.",
            "The shortest day was {days_since} {days} ago. The light comes back slowly at first, then faster every week.",
            "The turn is behind you. The sun already sets {sunset_later} {minutes} later than in mid-December.",
            "The light comes back in the evening first: sunset is {sunset_later} {minutes} later than in mid-December. The mornings follow in January.",
            "The shortest day is behind you. Every day from here is longer than the one before, all the way to June.",
            "The days now grow for half a year. Today is day {days_since} of it.",
            "The turn has happened, quietly, with no one watching. The light is coming back.",
            "By the calendar, winter has only just begun. The light is already a step ahead: the days are getting longer.",
            "You have made it past the shortest day. The next one is about a year away.",
            "Keep an eye on the late afternoons over the next few weeks. That is where you notice the light first.",
        ],
        "de": [
            "Die Sonnenwende ist vorbei. Noch kommt jeden Tag nur wenig Licht dazu, Ende Januar sind es schon rund drei Minuten.",
            "Der kürzeste Tag ist {days_since} {days} her. Das Licht kommt zurück, zuerst langsam, dann jede Woche schneller.",
            "Die Wende liegt hinter dir. Die Sonne geht schon {sunset_later} {minutes} später unter als Mitte Dezember.",
            "Am Abend kommt das Licht zuerst zurück: Die Sonne geht {sunset_later} {minutes} später unter als Mitte Dezember. Die Morgen folgen im Januar.",
            "Der kürzeste Tag liegt hinter dir. Ab jetzt ist jeder Tag länger als der davor, bis in den Juni.",
            "Ein halbes Jahr lang werden die Tage jetzt länger. Heute ist Tag {days_since} davon.",
            "Die Wende ist passiert, leise und ohne Zuschauer. Das Licht kommt zurück.",
            "Im Kalender hat der Winter gerade erst begonnen. Das Licht ist schon einen Schritt weiter: Die Tage werden länger.",
            "Den kürzesten Tag hast du geschafft. Der nächste kommt erst in rund einem Jahr.",
            "Achte in den nächsten Wochen auf den späten Nachmittag. Dort merkst du das Licht zuerst.",
        ],
    },

    # {darker_days} {days_since} {days}
    "darkest_over": {
        "en": [
            "Today is already longer than each of the last {darker_days} days. The light is further along than it feels.",
            "The {darker_days} darkest days of the winter lay on both sides of the solstice. They are already over.",
            "Not one of the last {darker_days} days was as long as today. And tomorrow it stays light a little longer still.",
            "The {darker_days} darkest days of the winter are behind you. It will not be that dark again until next December.",
            "The darkest days are the ones just before and just after the solstice. You already have the {darker_days} darkest behind you.",
            "The darkest stretch of the winter is done: {darker_days} days, every one of them shorter than today.",
            "The winter may still be long, but its {darker_days} darkest days are already over.",
        ],
        "de": [
            "Der heutige Tag ist schon länger als jeder der letzten {darker_days} Tage. Das Licht ist weiter, als es sich anfühlt.",
            "Rund um die Sonnenwende lagen die {darker_days} dunkelsten Tage des Winters. Sie sind schon vorbei.",
            "Von den letzten {darker_days} Tagen war keiner so lang wie heute. Und morgen bleibt es noch etwas länger hell.",
            "Die {darker_days} dunkelsten Tage des Winters liegen hinter dir. So dunkel wird es erst im nächsten Dezember wieder.",
            "Am dunkelsten sind die Tage kurz vor und kurz nach der Sonnenwende. Die {darker_days} dunkelsten hast du schon hinter dir.",
            "Der dunkelste Teil des Winters ist geschafft: {darker_days} Tage, und jeder davon war kürzer als heute.",
            "Der Winter kann noch lange dauern, aber seine {darker_days} dunkelsten Tage sind schon vorbei.",
        ],
    },
    "darkest_over.days": {
        "en": [
            "The three darkest days of the year are already behind you.",
            "The three darkest days of the year lay right around the solstice. They are already over.",
        ],
        "de": [
            "Die drei dunkelsten Tage des Jahres liegen schon hinter dir.",
            "Die drei dunkelsten Tage des Jahres lagen rund um die Sonnenwende. Sie sind schon vorbei.",
        ],
    },
    "darkest_over.week": {
        "en": [
            "The darkest week of the year is already over.",
            "Today is longer than each of the last seven days. The darkest week of the year is behind you.",
            "The darkest week of the year lay on both sides of the solstice. It is already over.",
            "The darkest week of the year is over, just in time for Christmas.",
        ],
        "de": [
            "Die dunkelste Woche des Jahres ist schon vorbei.",
            "Der heutige Tag ist länger als jeder der letzten sieben. Die dunkelste Woche des Jahres liegt hinter dir.",
            "Rund um die Sonnenwende lag die dunkelste Woche des Jahres. Sie ist schon vorbei.",
            "Die dunkelste Woche des Jahres ist vorbei, pünktlich zu Weihnachten.",
        ],
    },
    "darkest_over.fortnight": {
        "en": [
            "The two darkest weeks of the year are over, and the year itself is not even finished.",
            "Today is longer than each of the last fourteen days. The two darkest weeks of the year are behind you.",
        ],
        "de": [
            "Die zwei dunkelsten Wochen des Jahres sind vorbei, und das Jahr ist noch nicht einmal zu Ende.",
            "Der heutige Tag ist länger als jeder der letzten vierzehn. Die zwei dunkelsten Wochen des Jahres liegen hinter dir.",
        ],
    },
    "darkest_over.month": {
        "en": [
            "The thirty darkest days of the winter are behind you. It can still get colder, but not darker.",
            "The darkest month of the winter is over. It ran from early December until yesterday.",
        ],
        "de": [
            "Die dreissig dunkelsten Tage des Winters liegen hinter dir. Kälter kann es noch werden, dunkler nicht.",
            "Der dunkelste Monat des Winters ist vorbei. Er dauerte von Anfang Dezember bis gestern.",
        ],
    },

    # {minutes_left} {minutes} {days_to_solstice} {days}
    "near_shortest": {
        "en": [
            "The days only get {minutes_left} {minutes} shorter from here. Then comes the turn.",
            "Almost at the turning point: today is only {minutes_left} {minutes} longer than the shortest day will be.",
            "The days hardly get any shorter now: only {minutes_left} {minutes}, spread over {days_to_solstice} {days}.",
            "The shortening is almost over: the shortest day has only {minutes_left} {minutes} less light than today.",
            "Only {minutes_left} {minutes} separate today from the shortest day. The worst of it is done.",
            "{days_to_solstice} {days} until the turn, and only {minutes_left} {minutes} between today and the shortest day. Almost there.",
        ],
        "de": [
            "Die Tage werden nur noch um {minutes_left} {minutes} kürzer. Dann kommt die Wende.",
            "Fast am Wendepunkt: Der heutige Tag ist nur noch {minutes_left} {minutes} länger als der kürzeste.",
            "Viel kürzer werden die Tage nicht mehr: nur noch {minutes_left} {minutes}, verteilt auf {days_to_solstice} {days}.",
            "Das Kürzerwerden ist fast vorbei: Der kürzeste Tag hat nur noch {minutes_left} {minutes} weniger Licht als heute.",
            "Nur noch {minutes_left} {minutes} trennen den heutigen Tag vom kürzesten. Das Gröbste ist geschafft.",
            "Noch {days_to_solstice} {days} bis zur Wende, und nur noch {minutes_left} {minutes} zwischen heute und dem kürzesten Tag. Fast geschafft.",
        ],
    },

    # {sunset}
    "evenings_turned": {
        "en": [
            "The sun sets a few seconds later today than yesterday. It is staying light longer in the evening again, even before the solstice.",
            "A quiet sign: sunsets are already getting later again. {sunset} today, and later from here on.",
            "The earliest sunset of the year is behind you. This winter it will not get dark any earlier.",
            "It is not in the calendar: the sun is already setting a little later every day, before the solstice. Today at {sunset}.",
            "The darkest afternoon of the winter is already behind you. Every day now the sun sets a little later.",
            "Sunset at {sunset} - a few seconds later than yesterday. The light comes back in the evening first.",
        ],
        "de": [
            "Die Sonne geht heute ein paar Sekunden später unter als gestern. Am Abend bleibt es schon wieder länger hell, noch vor der Sonnenwende.",
            "Ein leises Zeichen: Die Sonnenuntergänge werden schon wieder später. Heute um {sunset}, und ab jetzt jeden Tag etwas später.",
            "Der früheste Sonnenuntergang des Jahres liegt hinter dir. Früher dunkel wird es diesen Winter nicht mehr.",
            "Im Kalender steht es nicht: Schon vor der Sonnenwende geht die Sonne jeden Tag etwas später unter. Heute um {sunset}.",
            "Der dunkelste Nachmittag des Winters liegt schon hinter dir. Die Sonne geht jetzt jeden Tag etwas später unter.",
            "Sonnenuntergang um {sunset} - ein paar Sekunden später als gestern. Am Abend kommt das Licht zuerst zurück.",
        ],
    },

    # {sunrise}
    "mornings_turned": {
        "en": [
            "The mornings are getting light earlier again too: sunrise at {sunrise} today, a little earlier each day.",
            "Sunrise is creeping earlier again - {sunrise} today. The dark mornings are on their way out.",
            "The day now grows in the morning and in the evening. Sunrise is at {sunrise} today, and earlier still tomorrow.",
            "The latest sunrise of the winter is behind you. Today the sun comes up at {sunrise}.",
            "Breakfast is slowly getting its light back. Sunrise is at {sunrise} today, a little sooner than yesterday.",
            "The evenings have been getting lighter since mid-December. Now the mornings follow: sunrise at {sunrise} today.",
            "Sunrise is at {sunrise} today. It is light enough to do without a lamp about half an hour before that.",
            "Leave the curtains open a little tonight. The morning light arrives a bit earlier every day now.",
        ],
        "de": [
            "Auch am Morgen wird es wieder früher hell: Sonnenaufgang heute um {sunrise}, jeden Tag ein wenig früher.",
            "Der Sonnenaufgang rückt wieder nach vorn - heute {sunrise}. Die dunklen Morgen sind auf dem Rückzug.",
            "Jetzt wächst der Tag am Morgen und am Abend. Die Sonne geht heute um {sunrise} auf, morgen noch etwas früher.",
            "Den spätesten Sonnenaufgang des Winters hast du hinter dir. Heute kommt die Sonne um {sunrise}.",
            "Beim Frühstück wird es langsam wieder heller. Die Sonne geht heute um {sunrise} auf, ein wenig früher als gestern.",
            "Abends wird es schon seit Mitte Dezember später dunkel. Jetzt wird es auch morgens früher hell: Sonnenaufgang heute um {sunrise}.",
            "Sonnenaufgang ist heute um {sunrise}. Ohne Lampe siehst du draussen schon rund eine halbe Stunde vorher genug.",
            "Lass heute Nacht die Vorhänge einen Spalt offen. Das Morgenlicht kommt jetzt jeden Tag etwas früher.",
        ],
    },

    # {hours_mark} {days_until} {when} {days} {days_dat}
    "hour_mark": {
        "en": [
            "The day passes {hours_mark} hours {when}. Another mark on the way back to summer.",
            "{hours_mark} hours of daylight is close: {days_until} more {days}.",
            "Nearly there: the day has more than {hours_mark} hours of light again {when}.",
            "A small reason to celebrate: {when} the day is back to {hours_mark} hours of light.",
            "More than {hours_mark} hours between sunrise and sunset: the day gets there {when}.",
        ],
        "de": [
            "Der Tag knackt {when} die {hours_mark}-Stunden-Marke. Wieder eine Etappe auf dem Weg zum Sommer.",
            "{hours_mark} Stunden Tageslicht sind nah: noch {days_until} {days}.",
            "Bald ist es so weit: Der Tag hat {when} wieder mehr als {hours_mark} Stunden Licht.",
            "Ein kleiner Grund zum Feiern: Der Tag ist {when} wieder bei {hours_mark} Stunden Licht.",
            "Zwischen Sonnenaufgang und Sonnenuntergang liegen {when} wieder mehr als {hours_mark} Stunden.",
        ],
    },
    "hour_mark.today": {
        "en": [
            "Today is the first day since the solstice with more than {hours_mark} hours of daylight.",
            "{hours_mark} hours of light, passed today. Tomorrow adds a little more.",
            "A small milestone: the day is over {hours_mark} hours long again.",
            "The day is now over {hours_mark} hours long, and it stays that way into the summer.",
            "From today there are more than {hours_mark} hours between sunrise and sunset. Yesterday it was still just short of that.",
        ],
        "de": [
            "Heute ist der erste Tag seit der Sonnenwende mit mehr als {hours_mark} Stunden Tageslicht.",
            "{hours_mark} Stunden Licht, heute geknackt. Morgen kommt noch etwas dazu.",
            "Ein kleiner Meilenstein: Der Tag ist wieder über {hours_mark} Stunden lang.",
            "Der Tag ist jetzt über {hours_mark} Stunden lang, und das bleibt so bis in den Sommer.",
            "Ab heute liegen mehr als {hours_mark} Stunden zwischen Sonnenaufgang und Sonnenuntergang. Gestern fehlte noch ein kleines Stück.",
        ],
    },

    # {hours_gained}
    "since_solstice": {
        "en": [
            "The light is coming back: since the solstice the day has grown by {hours_gained}.",
            "The year has added {hours_gained} of daylight since the shortest day. That is not nothing.",
            "Quietly, without ceremony, the year has handed back {hours_gained} of daylight since the solstice.",
            "The day is {hours_gained} longer than at the solstice. The evenings have gained more of it than the mornings.",
            "Since the solstice: {hours_gained} more light. It accumulates whether you notice it or not.",
            "{hours_gained} more daylight than at the solstice, and until June every day adds a little.",
            "Since the solstice you have been given {hours_gained} more daylight. You did not have to do a thing for it.",
            "{hours_gained} more daylight than on the shortest day, and no bad weather can take it back.",
            "Since the solstice the nights have become {hours_gained} shorter. The day got all of it.",
            "In case the winter feels long: the day is already {hours_gained} longer than at the solstice.",
            "From one day to the next you hardly notice it. Since the solstice it adds up to {hours_gained} more light.",
        ],
        "de": [
            "Das Licht kommt zurück: Seit der Sonnenwende ist der Tag um {hours_gained} gewachsen.",
            "Seit dem kürzesten Tag sind {hours_gained} Tageslicht dazugekommen. Das ist nicht nichts.",
            "Ganz ohne Aufhebens hat das Jahr seit der Sonnenwende {hours_gained} Tageslicht zurückgegeben.",
            "Der Tag ist {hours_gained} länger als zur Sonnenwende. Der Abend hat davon mehr bekommen als der Morgen.",
            "Seit der Sonnenwende: {hours_gained} mehr Licht. Das sammelt sich an, ob man es bemerkt oder nicht.",
            "{hours_gained} mehr Tageslicht als zur Sonnenwende, und bis in den Juni kommt jeden Tag etwas dazu.",
            "Seit der Sonnenwende hast du {hours_gained} Tageslicht dazubekommen. Du musstest nichts dafür tun.",
            "{hours_gained} mehr Tageslicht als am kürzesten Tag, und kein schlechtes Wetter nimmt sie wieder weg.",
            "Seit der Sonnenwende sind die Nächte um {hours_gained} kürzer geworden. Bekommen hat das alles der Tag.",
            "Falls sich der Winter lang anfühlt: Der Tag ist schon {hours_gained} länger als zur Sonnenwende.",
            "Von einem Tag auf den anderen merkt man es kaum. Seit der Sonnenwende sind es zusammen {hours_gained} mehr Licht.",
        ],
    },

    # {twin_date}
    "autumn_twin": {
        "en": [
            "The day is as long again as it was on {twin_date}. Only now it is getting longer.",
            "Today has as much daylight as {twin_date}. Do you remember what you did that day?",
            "The light is back to where it was on {twin_date}. From here it keeps going towards summer.",
            "Today is as long as {twin_date} was. The darkest part of the winter is behind you.",
            "No day since {twin_date} has been as long as today.",
            "All the days between {twin_date} and today were shorter than this one. Tomorrow is longer still.",
        ],
        "de": [
            "Der Tag ist wieder so lang wie am {twin_date}. Nur geht es jetzt aufwärts.",
            "Heute gibt es gleich viel Tageslicht wie am {twin_date}. Weisst du noch, was du da gemacht hast?",
            "Das Licht ist wieder so weit wie am {twin_date}. Von hier geht es weiter Richtung Sommer.",
            "Der heutige Tag ist so lang wie der {twin_date}. Der dunkelste Teil des Winters liegt hinter dir.",
            "Seit dem {twin_date} war kein Tag mehr so lang wie heute.",
            "Alle Tage zwischen dem {twin_date} und heute waren kürzer als der heutige. Morgen wird es noch ein Stück länger.",
        ],
    },

    # {delta} {minutes} {day_length} {sunrise} {sunset}
    "daily_gain": {
        "en": [
            "Today is {delta} {minutes} longer than yesterday. Small, but it happens again tomorrow.",
            "Another {delta} {minutes} of light today. Small enough to miss, steady enough to count on.",
            "{delta} {minutes} more light than yesterday. Within a week that adds up to a coffee break.",
            "{day_length} of light today, {delta} {minutes} more than yesterday.",
            "The day grew by {delta} {minutes} overnight. Nobody announced it, but it happened.",
            "{delta} {minutes} more light than yesterday, and the gain goes on tomorrow.",
            "{delta} {minutes} more light than yesterday, no longer than it takes to brush your teeth. Tomorrow adds the same again.",
            "Whatever the weather does today, the day is {delta} {minutes} longer than yesterday.",
        ],
        "de": [
            "Heute ist es {delta} {minutes} länger hell als gestern. Wenig, aber morgen passiert es wieder.",
            "Wieder {delta} {minutes} mehr Licht heute. Man merkt es kaum, aber es kommt jeden Tag etwas dazu.",
            "{delta} {minutes} mehr Licht als gestern. In einer Woche ergibt das schon eine Kaffeepause.",
            "{day_length} Licht heute, {delta} {minutes} mehr als gestern.",
            "Der Tag ist über Nacht um {delta} {minutes} gewachsen. Niemand hat es angekündigt, aber es ist passiert.",
            "{delta} {minutes} mehr Licht als gestern, und morgen geht es weiter.",
            "{delta} {minutes} mehr Licht als gestern, nicht länger als einmal Zähneputzen. Morgen kommt noch einmal so viel dazu.",
            "Egal, was das Wetter heute macht: Der Tag ist {delta} {minutes} länger als gestern.",
        ],
    },
    "daily_gain.fast": {
        "en": [
            "{delta} {minutes} more light than yesterday. The days are growing fast now.",
            "The days are racing now: +{delta} {minutes} since yesterday. You can see the difference within a week.",
            "Another {delta} {minutes} today. At this pace the evenings change from one week to the next.",
            "{delta} {minutes} more light than yesterday. In early January it took two or three days to gain that much.",
            "+{delta} {minutes} on yesterday. At this pace, a week adds more than twenty minutes.",
            "Look out of the window at dusk today, and again at the same time in a week. With {delta} more {minutes} of light a day, you will see the difference.",
        ],
        "de": [
            "{delta} {minutes} mehr Licht als gestern. Die Tage wachsen jetzt schnell.",
            "Die Tage legen jetzt richtig zu: +{delta} {minutes} seit gestern. Den Unterschied sieht man innert einer Woche.",
            "Wieder {delta} {minutes} mehr heute. In diesem Tempo verändern sich die Abende von Woche zu Woche.",
            "{delta} {minutes} mehr Licht als gestern. Anfang Januar brauchte es dafür noch zwei bis drei Tage.",
            "+{delta} {minutes} gegenüber gestern. In diesem Tempo sind es in einer Woche über zwanzig Minuten.",
            "Schau heute in der Dämmerung aus dem Fenster, und in einer Woche um die gleiche Zeit noch einmal. Bei {delta} {minutes} mehr Licht am Tag siehst du den Unterschied.",
        ],
    },

    # {milestone_time} {milestone_days} {when} {days} {days_dat} {sunset}
    # ({milestone_days} is absent at one day, leaving the {when} lines)
    "sunset_milestone": {
        "en": [
            "In {milestone_days} {days} the sun sets after {milestone_time} again. Something to look forward to.",
            "One for the calendar: in {milestone_days} {days} the sun stays up past {milestone_time}.",
            "Today the sun sets at {sunset}, in {milestone_days} {days_dat} not until after {milestone_time}. Every day it stays a little longer.",
            "Whatever you do at {milestone_time}: in {milestone_days} {days_dat} the sun will still be up while you do it.",
            "Sunset at {sunset} today. The next mark, {milestone_time}, is {milestone_days} {days} away.",
            "{milestone_days} more sleeps, and the sun does not set until after {milestone_time}.",
            "The sun sets after {milestone_time} {when}. The evenings stay light longer from week to week now.",
            "Sunset at {sunset} today, and after {milestone_time} {when}.",
            "The sun still up at {milestone_time}: that is back {when}.",
            "The sun sets after {milestone_time} {when}. That makes another half hour of evening light.",
        ],
        "de": [
            "In {milestone_days} {days_dat} geht die Sonne wieder nach {milestone_time} unter. Darauf kannst du dich freuen.",
            "Etwas für den Kalender: In {milestone_days} {days_dat} bleibt die Sonne bis nach {milestone_time}.",
            "Heute geht die Sonne um {sunset} unter, in {milestone_days} {days_dat} erst nach {milestone_time}. Sie bleibt jeden Tag ein wenig länger.",
            "Was auch immer du um {milestone_time} machst: In {milestone_days} {days_dat} steht die Sonne dabei noch am Himmel.",
            "Sonnenuntergang heute um {sunset}. Bis zur nächsten Marke, {milestone_time}, sind es noch {milestone_days} {days}.",
            "Noch {milestone_days} Mal schlafen, dann geht die Sonne erst nach {milestone_time} unter.",
            "Die Sonne geht {when} erst nach {milestone_time} unter. Abends bleibt es jetzt von Woche zu Woche länger hell.",
            "Sonnenuntergang heute um {sunset}, {when} erst nach {milestone_time}.",
            "Um {milestone_time} noch Sonne am Himmel: Das gibt es {when} wieder.",
            "Die Sonne geht {when} erst nach {milestone_time} unter. Dann ist wieder eine halbe Stunde Abendlicht gewonnen.",
        ],
    },

    # {milestone_time} {milestone_days} {when} {days} {days_dat} {sunrise}
    "sunrise_milestone": {
        "en": [
            "In {milestone_days} {days} the sun rises before {milestone_time} again. Step by step, the mornings get light earlier.",
            "Sunrise is at {sunrise} today. In {milestone_days} {days} it moves ahead of {milestone_time}.",
            "{milestone_days} more {days}, and the sun is up before {milestone_time}. That makes getting up a little easier.",
            "The sun rises before {milestone_time} {when}. Every week now, morning starts a little earlier.",
            "Sunrise at {sunrise} today, and before {milestone_time} {when}.",
            "The mornings are brightening: in {milestone_days} {days_dat} the sun is up before {milestone_time}.",
            "The alarm clock stays the same, the light comes earlier: {when} the sun rises before {milestone_time}.",
            "Out of the house at {milestone_time} with the sun already up: that is back {when}.",
        ],
        "de": [
            "In {milestone_days} {days_dat} geht die Sonne wieder vor {milestone_time} auf. Schritt für Schritt wird es morgens früher hell.",
            "Sonnenaufgang heute um {sunrise}. In {milestone_days} {days_dat} rückt er vor {milestone_time}.",
            "Noch {milestone_days} {days}, dann ist die Sonne schon vor {milestone_time} da. Damit fällt das Aufstehen ein bisschen leichter.",
            "Die Sonne geht {when} vor {milestone_time} auf. Mit jeder Woche beginnt der helle Tag jetzt etwas früher.",
            "Sonnenaufgang heute um {sunrise}, {when} schon vor {milestone_time}.",
            "Am Morgen wird es heller: In {milestone_days} {days_dat} ist die Sonne schon vor {milestone_time} oben.",
            "Der Wecker bleibt gleich, das Licht kommt früher: Die Sonne geht {when} vor {milestone_time} auf.",
            "Um {milestone_time} aus dem Haus, und die Sonne ist schon da: Das gibt es {when} wieder.",
        ],
    },

    # {noon_gain}
    "noon_sun": {
        "en": [
            "At midday the sun now stands {noon_gain} degrees higher in the sky than at the solstice. You can feel it on your face when it comes out.",
            "Every noon the sun stands a little higher, by now {noon_gain} degrees above its lowest point in December. A south-facing wall is a good place to warm up.",
            "At noon the sun stands {noon_gain} degrees higher than at the solstice. It is not just staying longer, it is getting stronger.",
            "Midday shadows are getting shorter: the sun already stands {noon_gain} degrees higher than at the solstice.",
            "Since the solstice the noon sun has climbed {noon_gain} degrees higher. On a sheltered bench in the sun, you feel the difference.",
            "At noon the sun stands {noon_gain} degrees higher than at the solstice. For comparison: a fist held out at arm's length covers about ten.",
        ],
        "de": [
            "Mittags steht die Sonne jetzt {noon_gain} Grad höher am Himmel als zur Sonnenwende. Wenn sie herauskommt, spürst du das im Gesicht.",
            "Die Sonne steht jeden Mittag etwas höher, inzwischen {noon_gain} Grad über ihrem Tiefstand im Dezember. An einer Südwand kann man sich schon aufwärmen.",
            "Am Mittag steht die Sonne {noon_gain} Grad höher als zur Sonnenwende. Sie bleibt nicht nur länger, sie wird auch kräftiger.",
            "Die Schatten am Mittag werden kürzer: Die Sonne steht schon {noon_gain} Grad höher als zur Sonnenwende.",
            "Seit der Sonnenwende ist die Mittagssonne {noon_gain} Grad höher geklettert. Auf einer windgeschützten Bank an der Sonne spürst du den Unterschied.",
            "Mittags steht die Sonne {noon_gain} Grad höher als zur Sonnenwende. Zum Vergleich: Eine Faust am ausgestreckten Arm ist etwa zehn Grad hoch.",
        ],
    },

    # {dusk} {sunset}
    "dusk_light": {
        "en": [
            "The sun sets at {sunset}, but it stays light enough to be outside until about {dusk}.",
            "Sunset is not the end of the day: outside you can see well enough until around {dusk}.",
            "After sunset at {sunset}, the blue hour lasts until about {dusk}. Worth a walk.",
            "Daylight officially ends at {sunset}. In practice you can walk without a lamp until about {dusk}.",
            "Sunset at {sunset}, but properly dark only after {dusk}. The evening starts gently.",
            "The time between {sunset} and {dusk} is the blue hour. Lit windows look their best in it.",
            "There is light enough for the way home until about {dusk}, even though the sun sets at {sunset}.",
            "Dusk lasts until around {dusk} today. The best colours in the sky often come only after the sun has set.",
        ],
        "de": [
            "Die Sonne geht um {sunset} unter, aber hell genug für draussen bleibt es bis etwa {dusk}.",
            "Mit dem Sonnenuntergang ist der Tag noch nicht vorbei: Draussen siehst du bis gegen {dusk} genug.",
            "Nach dem Sonnenuntergang um {sunset} dauert die blaue Stunde bis etwa {dusk}. Ein Spaziergang lohnt sich.",
            "Offiziell endet das Tageslicht um {sunset}. Tatsächlich kommst du bis etwa {dusk} ohne Lampe aus.",
            "Sonnenuntergang um {sunset}, richtig dunkel wird es erst nach {dusk}. Der Abend fängt sanft an.",
            "Die Zeit zwischen {sunset} und {dusk} ist die blaue Stunde. Erleuchtete Fenster sehen darin am schönsten aus.",
            "Für den Heimweg reicht das Licht bis etwa {dusk}, auch wenn die Sonne schon um {sunset} untergeht.",
            "Die Dämmerung dauert heute bis gegen {dusk}. Die schönsten Farben am Himmel kommen oft erst, wenn die Sonne schon weg ist.",
        ],
    },

    # {day_length} {sunset}
    "peak_light": {
        "en": [
            "{day_length} of daylight today, sunset at {sunset}. These are the days you dream of in December.",
            "{day_length} from sunrise to sunset. After work there is still a whole bright evening left.",
            "Sunset at {sunset}. There is no need to hurry anything today.",
            "Light from early morning to well past {sunset}. Days like this have room for everything.",
            "{day_length} between sunrise and sunset. There is time today for the thing you keep postponing.",
            "{day_length} of daylight. On days like this it is still light for a swim after work.",
            "Sunset is at {sunset}, but the sky in the north-west stays bright long after that.",
        ],
        "de": [
            "{day_length} Tageslicht heute, Sonnenuntergang um {sunset}. Von solchen Tagen träumt man im Dezember.",
            "{day_length} von Sonnenaufgang bis Sonnenuntergang. Nach der Arbeit bleibt noch ein ganzer heller Abend.",
            "Sonnenuntergang um {sunset}. Heute eilt nichts.",
            "Licht vom frühen Morgen bis weit nach {sunset}. Solche Tage haben Platz für alles.",
            "{day_length} zwischen Aufgang und Untergang. Heute ist Zeit für das, was du immer aufschiebst.",
            "{day_length} Tageslicht. An solchen Tagen ist es auch beim Schwimmen nach Feierabend noch hell.",
            "Sonnenuntergang ist um {sunset}, aber im Nordwesten bleibt der Himmel noch lange danach hell.",
        ],
    },

    # -- weather --------------------------------------------------------------

    # {grey_days} {days} {days_dat} {sun_hours} {hours}
    "first_sun": {
        "en": [
            "After {grey_days} grey {days}, a sunny one: about {sun_hours} {hours} of sun today.",
            "The sun is back. The first proper sunshine in {grey_days} {days} - around {sun_hours} {hours} of it.",
            "{grey_days} {days} without much sun, and now this: roughly {sun_hours} {hours} today.",
            "Finally. After {grey_days} {days} of grey, today brings about {sun_hours} {hours} of sunshine.",
            "The grey has broken: about {sun_hours} {hours} of sun today, after {grey_days} grey {days}.",
            "Around {sun_hours} {hours} of sun today. That is more than on any of the last {grey_days} {days}.",
        ],
        "de": [
            "Nach {grey_days} grauen {days_dat} ein sonniger: rund {sun_hours} {hours} Sonne heute.",
            "Die Sonne ist zurück. Der erste richtige Sonnentag seit {grey_days} {days_dat} - etwa {sun_hours} {hours}.",
            "{grey_days} {days} ohne viel Sonne, und jetzt das: heute ungefähr {sun_hours} {hours}.",
            "Endlich. Nach {grey_days} {days_dat} Grau bringt heute rund {sun_hours} {hours} Sonnenschein.",
            "Das Grau ist aufgerissen: etwa {sun_hours} {hours} Sonne heute, nach {grey_days} grauen {days_dat}.",
            "Rund {sun_hours} {hours} Sonne heute. Das ist mehr als an jedem der letzten {grey_days} {days}.",
        ],
    },

    # {sunny_day} {when} {sun_hours} {hours}
    "sun_ahead": {
        "en": [
            "Something to look forward to: {sunny_day} brings about {sun_hours} {hours} of sunshine.",
            "The sun is coming back {when}: around {sun_hours} {hours} of it on {sunny_day}.",
            "{sunny_day} has sun in the forecast, about {sun_hours} {hours}. Worth keeping some time free for it.",
            "Hold on until {sunny_day}: the forecast promises around {sun_hours} {hours} of sun.",
            "The next sunny day is {sunny_day}, with around {sun_hours} {hours} of sun.",
            "Keep {sunny_day} in mind: about {sun_hours} {hours} of sunshine are in the forecast.",
            "If you have something planned outside, make it {sunny_day}: around {sun_hours} {hours} of sun are expected.",
        ],
        "de": [
            "Etwas, worauf du dich freuen kannst: Der {sunny_day} bringt rund {sun_hours} {hours} Sonne.",
            "Die Sonne kommt {when} zurück: etwa {sun_hours} {hours} lang am {sunny_day}.",
            "Für {sunny_day} steht Sonne in der Vorhersage, ungefähr {sun_hours} {hours}. Halt dir etwas Zeit dafür frei.",
            "Bis {sunny_day} durchhalten: Die Vorhersage verspricht rund {sun_hours} {hours} Sonne.",
            "Der nächste sonnige Tag ist der {sunny_day}, mit rund {sun_hours} {hours} Sonne.",
            "Merk dir den {sunny_day}: Angesagt sind etwa {sun_hours} {hours} Sonne.",
            "Wenn du etwas draussen vorhast, nimm den {sunny_day}: Dann sind rund {sun_hours} {hours} Sonne angesagt.",
        ],
    },

    # the sunny day is tomorrow, so no weekday
    "sun_ahead.tomorrow": {
        "en": [
            "The sun is coming tomorrow: about {sun_hours} {hours} of it.",
            "Something to look forward to: tomorrow brings around {sun_hours} {hours} of sun.",
            "One more sleep, then the sun comes out: around {sun_hours} {hours} are forecast.",
            "If you have something planned outside, wait until tomorrow: around {sun_hours} {hours} of sun are expected.",
            "Not much sun today, but about {sun_hours} {hours} of it tomorrow.",
        ],
        "de": [
            "Morgen kommt die Sonne: etwa {sun_hours} {hours} lang.",
            "Etwas, worauf du dich freuen kannst: Morgen gibt es rund {sun_hours} {hours} Sonne.",
            "Noch einmal schlafen, dann kommt die Sonne: Rund {sun_hours} {hours} sind angesagt.",
            "Wenn du etwas draussen vorhast, warte bis morgen: Dann sind rund {sun_hours} {hours} Sonne angesagt.",
            "Heute wenig Sonne, morgen dafür etwa {sun_hours} {hours}.",
        ],
    },

    # the evening of a sunny day, with another one to follow
    "sun_ahead.again": {
        "en": [
            "Tomorrow brings sun again: about {sun_hours} {hours} of it.",
            "Tomorrow carries on like today: around {sun_hours} {hours} of sunshine.",
            "Tomorrow looks bright again, with about {sun_hours} {hours} of sun. Worth planning something outside.",
            "Another sunny day tomorrow: about {sun_hours} {hours}. Good news to go to sleep on.",
            "Keep the sunglasses by the door: tomorrow there are about {sun_hours} {hours} of sun again.",
            "Tomorrow is another day for going out at midday, with around {sun_hours} {hours} of sun.",
        ],
        "de": [
            "Morgen gibt es wieder Sonne: etwa {sun_hours} {hours}.",
            "Morgen geht es so weiter wie heute: rund {sun_hours} {hours} Sonnenschein.",
            "Morgen sieht es wieder hell aus, mit etwa {sun_hours} {hours} Sonne. Es lohnt sich, etwas draussen zu planen.",
            "Morgen wieder ein Sonnentag: etwa {sun_hours} {hours}. Eine gute Nachricht zum Einschlafen.",
            "Lass die Sonnenbrille bei der Tür liegen: Morgen gibt es noch einmal etwa {sun_hours} {hours} Sonne.",
            "Auch morgen lohnt es sich, über Mittag hinauszugehen: Rund {sun_hours} {hours} Sonne sind angesagt.",
        ],
    },

    # (none)
    "hochnebel": {
        "en": [
            "A lid of low cloud today, with clear sky above it. A few hundred metres up, the sun is out.",
            "Hochnebel: grey down here, blue above. Any hill that pokes through the lid is in sunshine.",
            "The grey today is only a layer. Above it the sun is shining - worth a trip up if you can.",
            "A day under low cloud. Anyone standing on a mountain now is looking down on a sea of fog.",
            "The cloud today sits low and flat, and the sky above it is clear. The sun is shining, just higher up.",
            "Grey below, sun above: today's cloud is a flat lid. The nearest hill or mountain railway may be enough to get over it.",
            "A lid of low cloud today. It keeps the nights milder underneath, and the sun is waiting just above.",
            "Have a look at a mountain webcam today: up there the sky is most likely blue.",
            "Low cloud like today's is often only a few hundred metres thick. Above it, the sun is shining.",
            "Low cloud turns things upside down: up on the mountains it is now often warmer than down here.",
        ],
        "de": [
            "Heute liegt ein Deckel aus tiefen Wolken über dem Land, darüber klarer Himmel. Ein paar hundert Meter höher scheint die Sonne.",
            "Hochnebel: unten grau, oben blau. Jeder Hügel, der durch den Deckel ragt, liegt an der Sonne.",
            "Das Grau heute ist nur eine Schicht. Darüber scheint die Sonne - wer kann, fährt hinauf.",
            "Ein Hochnebeltag. Wer jetzt auf einem Berg steht, schaut auf ein Nebelmeer hinunter.",
            "Die Wolken liegen heute tief und flach, der Himmel darüber ist klar. Die Sonne scheint, nur weiter oben.",
            "Unten grau, oben Sonne: Die Wolke ist heute ein flacher Deckel. Der nächste Hügel oder die nächste Bergbahn reicht vielleicht, um darüber zu kommen.",
            "Hochnebel heute. Darunter bleiben die Nächte milder, und gleich darüber wartet die Sonne.",
            "Schau heute einmal auf eine Webcam in den Bergen: Dort oben ist der Himmel sehr wahrscheinlich blau.",
            "Hochnebel wie heute ist oft nur ein paar hundert Meter dick. Darüber scheint die Sonne.",
            "Verkehrte Welt bei Hochnebel: Oben in den Bergen ist es jetzt oft wärmer als hier unten.",
        ],
    },

    # {snow_cm}
    "snow": {
        "en": [
            "Snow today. Wherever it settles, it gets brighter and quieter at once.",
            "Fresh snow: the brightest thing winter does. Even a dull sky looks lighter over it.",
            "Snow today: tracks on the path, a quieter town, and a good reason for a hot drink.",
            "A snow day. For a while everything looks new, even the street outside the front door.",
            "Snow today. If it settles, tonight will be brighter than usual.",
            "Snow today. Every branch and fence gets a white outline, and the town looks freshly drawn.",
        ],
        "de": [
            "Heute Schnee. Wo er liegen bleibt, wird es gleich heller und stiller.",
            "Frischer Schnee: das Hellste, was der Winter kann. Selbst ein trüber Himmel wirkt darüber heller.",
            "Heute Schnee: Spuren auf dem Weg, eine leisere Stadt und ein guter Grund für etwas Heisses in der Tasse.",
            "Ein Schneetag. Für eine Weile sieht alles neu aus, sogar die Strasse vor der Haustür.",
            "Heute Schnee. Bleibt er liegen, wird die Nacht heller als sonst.",
            "Heute Schnee. Jeder Ast und jeder Zaun bekommt eine weisse Kontur, und die Stadt sieht aus wie frisch gezeichnet.",
        ],
    },
    "snow.fresh": {
        "en": [
            "{snow_cm} cm of fresh snow today. The world goes quiet and bright at the same time.",
            "Around {snow_cm} cm of new snow. Every sound is muffled, and suddenly the light comes from below as well.",
            "Fresh snow, about {snow_cm} cm. Even under a grey sky it is clearly brighter outside now.",
            "About {snow_cm} cm of new snow. Enough to make the whole neighbourhood quieter.",
            "{snow_cm} cm of snow today. Tonight the streets will be much brighter than usual.",
        ],
        "de": [
            "{snow_cm} cm Neuschnee heute. Die Welt wird gleichzeitig still und hell.",
            "Rund {snow_cm} cm Neuschnee. Alles klingt gedämpft, und das Licht kommt plötzlich auch von unten.",
            "Neuschnee, etwa {snow_cm} cm. Selbst unter grauem Himmel ist es draussen jetzt deutlich heller.",
            "Etwa {snow_cm} cm Neuschnee. Genug, damit das ganze Quartier leiser wird.",
            "{snow_cm} cm Schnee heute. Am Abend sind die Strassen damit viel heller als sonst.",
        ],
    },
    # (none) - the first snow in over a month, in autumn or the darkening
    "snow.first": {
        "en": [
            "The first snow of the season. People stop at the window for it, however often they have seen it.",
            "Snow for the first time this season. Everything outside gets quieter with it.",
            "First snow. Today everyone is talking about it.",
            "The first snow of the season. Even a thin layer makes the town look new.",
        ],
        "de": [
            "Der erste Schnee der Saison. Dafür bleibt man am Fenster stehen, egal wie oft man ihn schon gesehen hat.",
            "Schnee, zum ersten Mal in dieser Saison. Draussen wird damit alles leiser.",
            "Erster Schnee. Davon reden heute alle.",
            "Der erste Schnee der Saison. Schon eine dünne Schicht lässt die Stadt neu aussehen.",
        ],
    },
    "snow.alpine": {
        "en": [
            "Snow up here today. Good for the slopes, good for the sledge run, good for the quiet.",
            "Fresh snow today. Tomorrow morning the first tracks in it could be yours.",
            "Fresh snow on the mountain. When the sun comes back, it will be dazzling.",
            "Snow today. Up here that is simply part of life.",
            "A snow day on the mountain. In the huts the stoves are lit and the windows steam up.",
        ],
        "de": [
            "Hier oben schneit es heute. Gut für die Pisten, gut für den Schlittelweg, gut für die Ruhe.",
            "Neuschnee heute. Morgen früh könnten die ersten Spuren darin deine sein.",
            "Neuschnee am Berg. Wenn die Sonne zurückkommt, wird es blendend hell.",
            "Schnee heute. Hier oben gehört das einfach dazu.",
            "Ein Schneetag am Berg. In den Hütten brennen die Öfen, und die Fenster beschlagen.",
        ],
    },

    # {sun_hours} {hours}
    "sunny_today": {
        "en": [
            "About {sun_hours} {hours} of sunshine today. There must be time for at least one of them.",
            "A bright one: around {sun_hours} {hours} of sun in the forecast.",
            "The sun has the day - roughly {sun_hours} {hours} of it.",
            "Sunshine for most of the day - about {sun_hours} {hours}.",
            "Around {sun_hours} {hours} of sun today. A good day to take something outside that you usually do indoors.",
        ],
        "de": [
            "Rund {sun_hours} {hours} Sonne heute. Für mindestens eine davon findet sich bestimmt Zeit.",
            "Ein heller Tag: etwa {sun_hours} {hours} Sonne in der Vorhersage.",
            "Die Sonne hat heute das Sagen - ungefähr {sun_hours} {hours}.",
            "Mehr Sonne als Wolken heute: rund {sun_hours} {hours} Sonnenschein.",
            "Etwa {sun_hours} {hours} Sonne heute. Ein guter Tag, um etwas draussen zu machen, das sonst drinnen stattfindet.",
        ],
    },
    "sunny_today.winter": {
        "en": [
            "Winter sun today, about {sun_hours} {hours} of it. Low, warm on the face, and golden all day long.",
            "A clear winter day: around {sun_hours} {hours} of sunshine. These are the days that carry you through.",
            "Sun in the cold season - roughly {sun_hours} {hours}. The light is low and long, and everything glows in it.",
            "About {sun_hours} {hours} of sun today. In this part of the year, that is a gift.",
            "Around {sun_hours} {hours} of sun today. The low sun lights up rooms right to the back wall.",
            "A bright day: about {sun_hours} {hours} of sunshine. Long shadows, clear air, and colour back in everything.",
            "Sunshine for about {sun_hours} {hours} today. Enough to warm a south-facing wall, even at this time of year.",
        ],
        "de": [
            "Wintersonne heute, rund {sun_hours} {hours}. Tief, warm im Gesicht, und den ganzen Tag golden.",
            "Ein klarer Wintertag: etwa {sun_hours} {hours} Sonnenschein. Solche Tage tragen einen durch.",
            "Sonne in der kalten Jahreszeit - ungefähr {sun_hours} {hours}. Das Licht ist tief und lang, und alles leuchtet darin.",
            "Rund {sun_hours} {hours} Sonne heute. In diesem Teil des Jahres ist das ein Geschenk.",
            "Rund {sun_hours} {hours} Sonne heute. Die tiefe Sonne leuchtet die Zimmer bis zur Rückwand aus.",
            "Ein heller Tag: etwa {sun_hours} {hours} Sonnenschein. Lange Schatten, klare Luft, und alles hat wieder Farbe.",
            "Etwa {sun_hours} {hours} Sonnenschein heute. Eine Hauswand nach Süden wird davon sogar um diese Jahreszeit warm.",
        ],
    },

    # {temp_high} {since_date}
    "warmest_since": {
        "en": [
            "Up to {temp_high} today - the warmest day since {since_date}.",
            "{temp_high} at its warmest: no day has been this mild since {since_date}.",
            "The mildest day since {since_date}, reaching about {temp_high}. The air feels different.",
            "Up to {temp_high} today. The last day this warm was {since_date}.",
            "{temp_high} today. The thermometer has not climbed this high since {since_date}.",
        ],
        "de": [
            "Bis {temp_high} heute - der wärmste Tag seit dem {since_date}.",
            "{temp_high} in der Spitze: So mild war es seit dem {since_date} nicht mehr.",
            "Der mildeste Tag seit dem {since_date}, mit rund {temp_high}. Die Luft fühlt sich anders an.",
            "Bis {temp_high} heute. Der letzte so warme Tag war der {since_date}.",
            "{temp_high} heute. So hoch kletterte das Thermometer zuletzt am {since_date}.",
        ],
    },
    "warmest_since.month": {
        "en": [
            "Up to {temp_high} today - the warmest day in a month.",
            "No day in the past month has been this warm: {temp_high} at the peak.",
            "{temp_high} today. You would have to go back more than a month for a milder day.",
            "{temp_high} today. The thermometer has not climbed this high in a month.",
        ],
        "de": [
            "Bis {temp_high} heute - der wärmste Tag seit einem Monat.",
            "Kein Tag im letzten Monat war so warm: {temp_high} in der Spitze.",
            "{temp_high} heute. Für einen milderen Tag müsstest du über einen Monat zurückgehen.",
            "{temp_high} heute. So hoch kletterte das Thermometer seit einem Monat nicht mehr.",
        ],
    },

    # {uv}
    "uv_strength": {
        "en": [
            "UV index {uv} at midday. The sun has real strength again - you can feel it on your skin.",
            "The midday sun reaches UV {uv} today. Winter sun does not usually manage that; this one does.",
            "UV {uv}: the sun is strong enough again to warm a wall, and your face.",
            "UV index {uv} today. From 3 upwards sunscreen makes sense again - that is how strong the sun already is.",
            "At midday the UV index reaches {uv}. On a sheltered bench the sun warms properly again.",
        ],
        "de": [
            "UV-Index {uv} am Mittag. Die Sonne hat wieder echte Kraft - man spürt sie auf der Haut.",
            "Die Mittagssonne erreicht heute UV {uv}. Das schafft Wintersonne normalerweise nicht; diese schon.",
            "UV {uv}: Die Sonne ist wieder stark genug, um eine Mauer zu wärmen, und dein Gesicht.",
            "UV-Index {uv} heute. Ab 3 ist Sonnencreme wieder sinnvoll - so stark ist die Sonne schon.",
            "Am Mittag erreicht der UV-Index {uv}. Auf einer geschützten Bank wärmt die Sonne wieder richtig.",
        ],
    },

    # {week_hours} {past_week_hours}
    "sunny_week": {
        "en": [
            "The next seven days bring clearly more sun than the last seven: about {week_hours} hours instead of {past_week_hours}.",
            "It is getting brighter: around {week_hours} hours of sun over the next seven days, after {past_week_hours} in the last seven.",
            "{week_hours} hours of sun forecast for the next seven days. The last seven managed {past_week_hours}.",
            "Around {week_hours} hours of sun in the next seven days, up from {past_week_hours} in the last seven. A week to look forward to.",
            "The sunnier week is the one ahead of you: about {week_hours} hours of sunshine. The past one had {past_week_hours}.",
        ],
        "de": [
            "Die nächsten sieben Tage bringen deutlich mehr Sonne als die letzten sieben: rund {week_hours} statt {past_week_hours} Stunden.",
            "Es wird heller: etwa {week_hours} Stunden Sonne in den nächsten sieben Tagen, nach {past_week_hours} in den letzten sieben.",
            "{week_hours} Sonnenstunden sind für die nächsten sieben Tage angesagt. Die letzten sieben schafften {past_week_hours}.",
            "Rund {week_hours} Sonnenstunden in den nächsten sieben Tagen, nach {past_week_hours} in den letzten sieben. Eine Woche zum Vorfreuen.",
            "Die sonnigere Woche liegt vor dir: etwa {week_hours} Stunden Sonnenschein. Die vergangene hatte {past_week_hours}.",
        ],
    },

    # (none)
    "fog": {
        "en": [
            "Fog today. Above it - often only a few hundred metres up - the sun is usually out.",
            "Everything has soft edges today. Fog often lifts in the course of the day, and up on the hills it may already be clear.",
            "A fog day: quiet, close and calm. If you can get a little higher, there is a fair chance of sun above it.",
            "Fog today: the world shrinks to a few streets, and the light turns soft and silver.",
            "Fog today. As you walk, trees and houses appear one by one, first grey, then in colour.",
            "A foggy day. Spider webs and twigs hang full of drops - fog shows what you usually overlook.",
        ],
        "de": [
            "Heute Nebel. Darüber - oft nur ein paar hundert Meter höher - scheint meistens die Sonne.",
            "Alles hat heute weiche Kanten. Nebel löst sich oft im Lauf des Tages auf, und oben auf den Hügeln ist es vielleicht schon klar.",
            "Ein Nebeltag: gedämpft, nah und ruhig. Wer etwas höher kommt, hat gute Chancen auf Sonne darüber.",
            "Nebel heute: Die Welt schrumpft auf ein paar Strassen, und das Licht wird weich und silbern.",
            "Nebel heute. Beim Gehen tauchen Bäume und Häuser eines nach dem anderen auf, erst grau, dann in Farbe.",
            "Ein Nebeltag. Spinnweben und Zweige hängen voller Tropfen - der Nebel zeigt, was man sonst übersieht.",
        ],
    },
    "fog.alpine": {
        "en": [
            "Fog today. Up here that is often cloud passing through - it can clear as fast as it came.",
            "Fog on the mountain. When it tears open, the view is all the sharper for it.",
            "In the fog today. Often a few hundred metres up or down are enough to get out of it.",
            "Fog up here often means standing right inside a cloud. Its droplets settle in hair and wool.",
            "Fog brings everything close: the next tree, the next house, a church bell from somewhere below.",
            "Fog today. The webcams further up may already show blue sky.",
        ],
        "de": [
            "Heute Nebel. Hier oben sind das oft durchziehende Wolken - sie können so schnell verschwinden, wie sie kamen.",
            "Nebel am Berg. Wenn er aufreisst, ist die Sicht umso klarer.",
            "Nebel hier oben. Oft reichen ein paar hundert Meter hinauf oder hinunter, um herauszukommen.",
            "Bei Nebel steht man hier oben oft mitten in einer Wolke. Ihre Tropfen setzen sich in Haare und Wolle.",
            "Der Nebel holt alles nah heran: den nächsten Baum, das nächste Haus, eine Kirchenglocke von irgendwo unten.",
            "Nebel heute. Auf den Webcams weiter oben ist vielleicht schon blauer Himmel zu sehen.",
        ],
    },

    # {temp_low}
    "frost_clear": {
        "en": [
            "Frost overnight, down to {temp_low}, then sun. Cold and bright is the best kind of winter day.",
            "{temp_low} in the morning, then sun. Where it reaches, the frost melts; in the shade the grass often stays white all day.",
            "A frosty start at {temp_low}, with sun to follow. Crunching grass, clear air, long shadows.",
            "Frost and sunshine: {temp_low} overnight, blue sky by day. The cold looks its best like this.",
            "Down to {temp_low} last night, and sun today. Breath clouds, bright air, white roofs.",
        ],
        "de": [
            "Frost in der Nacht, bis {temp_low}, dann Sonne. Kalt und hell ist die beste Sorte Wintertag.",
            "{temp_low} am Morgen, dann Sonne. Wo sie hinkommt, taut der Reif; im Schatten bleibt das Gras oft den ganzen Tag weiss.",
            "Ein frostiger Start mit {temp_low}, danach Sonne. Knirschendes Gras, klare Luft, lange Schatten.",
            "Frost und Sonnenschein: {temp_low} in der Nacht, tagsüber blauer Himmel. So sieht die Kälte am schönsten aus.",
            "Bis {temp_low} letzte Nacht, und heute Sonne. Atemwolken, helle Luft, weisse Dächer.",
        ],
    },

    # {temp_low}
    "frost": {
        "en": [
            "Frost overnight, down to {temp_low}. In the morning, roofs, cars and grass look dusted with sugar.",
            "{temp_low} overnight. On nights like this the puddles often get a paper-thin layer of ice.",
            "A frosty night at {temp_low}. It is the kind of cold that makes coming back inside a pleasure.",
            "Down to {temp_low} last night. Hoarfrost outlines every blade of grass and every fence wire.",
            "A frosty night, down to {temp_low}. Afterwards the air is often so clear that you can see further than usual.",
        ],
        "de": [
            "Frost in der Nacht, bis {temp_low}. Am Morgen sehen Dächer, Autos und Gras aus wie mit Zucker bestäubt.",
            "{temp_low} in der Nacht. Auf den Pfützen bildet sich dann oft eine hauchdünne Eisschicht.",
            "Eine Frostnacht mit {temp_low}. Die Sorte Kälte, die das Heimkommen zum Vergnügen macht.",
            "Bis {temp_low} letzte Nacht. Der Reif zeichnet jeden Grashalm und jeden Zaundraht nach.",
            "Eine Frostnacht, bis {temp_low}. Danach ist die Luft oft so klar, dass man weiter sieht als sonst.",
        ],
    },
    "frost.first": {
        "en": [
            "The first frost of the season: {temp_low} overnight. White grass and white roofs make the morning brighter.",
            "{temp_low} last night - the first frost of the season. It makes sloes and Brussels sprouts sweeter.",
            "First frost, {temp_low} at the coldest. Time for the good gloves.",
            "The season's first frost: {temp_low} last night. The gardens get their first silver edges.",
        ],
        "de": [
            "Der erste Frost der Saison: {temp_low} in der Nacht. Weisses Gras und weisse Dächer machen den Morgen heller.",
            "{temp_low} letzte Nacht - der erste Frost der Saison. Er macht Schlehen und Rosenkohl süsser.",
            "Erster Frost, {temp_low} in der kältesten Stunde. Zeit für die guten Handschuhe.",
            "Der erste Frost der Saison: {temp_low} letzte Nacht. Die Gärten bekommen ihre ersten silbernen Ränder.",
        ],
    },

    # {temp_high}
    "mild_day": {
        "en": [
            "Up to {temp_high} today. A day to leave the jacket open and stay out a little longer.",
            "{temp_high} at this time of year: mild enough for a coffee outside, with a coat on.",
            "A mild day, up to {temp_high}. Good for a long walk with no hurry to get back.",
            "{temp_high} today. A day like this, so late in the year, is a small bonus.",
            "{temp_high} today: a day to open the windows and air the house through.",
        ],
        "de": [
            "Bis {temp_high} heute. Ein Tag für die offene Jacke und ein bisschen länger draussen.",
            "{temp_high} um diese Jahreszeit: mild genug für einen Kaffee draussen, mit Mantel.",
            "Ein milder Tag, bis {temp_high}. Gut für einen langen Spaziergang, ohne Eile heimzukommen.",
            "{temp_high} heute. So ein Tag, so spät im Jahr, ist eine kleine Zugabe.",
            "{temp_high} heute: ein Tag, um die Fenster aufzumachen und das Haus durchzulüften.",
        ],
    },

    # (none)
    "rainy_day": {
        "en": [
            "Rain today. A good day for the things that happen indoors: soup on the stove, a book, a long phone call.",
            "A rainy day, and you are missing nothing outside. Days like this are what warm rooms are for.",
            "A wet day. Reading is even better with rain on the window.",
            "Plenty of rain today. The cinema, the sauna and the sofa were all made for this.",
            "A rainy day. Good weather for the slow jobs: sorting photos, baking, finishing that puzzle.",
            "Rain today. Anyone who goes out anyway has the paths almost to themselves.",
        ],
        "de": [
            "Heute regnet es. Ein guter Tag für alles, was drinnen passiert: Suppe auf dem Herd, ein Buch, ein langes Telefonat.",
            "Ein Regentag, und draussen verpasst du nichts. Für solche Tage gibt es warme Zimmer.",
            "Ein nasser Tag. Wenn der Regen ans Fenster klopft, liest es sich besonders gut.",
            "Viel Regen heute. Kino, Sauna und Sofa sind dafür gemacht.",
            "Ein Regentag. Gutes Wetter für die langsamen Dinge: Fotos sortieren, backen, das Puzzle fertig machen.",
            "Regen heute. Wer trotzdem hinausgeht, hat die Wege fast für sich allein.",
        ],
    },

    # {temp_change}
    "warming": {
        "en": [
            "The thermometer is climbing: in a few days it will be about {temp_change}°C warmer.",
            "Milder days are on the way: around {temp_change}°C more in a few days.",
            "In a few days a lighter jacket may be enough: it is getting around {temp_change}°C milder.",
            "Two or three cooler days first, then it gets about {temp_change}°C milder.",
            "Good news from the forecast: warmer air is coming, and in a few days it brings around {temp_change}°C more.",
        ],
        "de": [
            "Das Thermometer klettert: In ein paar Tagen ist es rund {temp_change}°C wärmer.",
            "Mildere Tage sind unterwegs: In ein paar Tagen sind es etwa {temp_change}°C mehr.",
            "In ein paar Tagen reicht vielleicht die dünnere Jacke: Es wird etwa {temp_change}°C milder.",
            "Zuerst noch zwei, drei kühlere Tage, dann wird es rund {temp_change}°C milder.",
            "Gute Nachrichten aus der Vorhersage: Wärmere Luft kommt und bringt in ein paar Tagen etwa {temp_change}°C mehr.",
        ],
    },

    # {streak_days} {days}
    "sunny_streak": {
        "en": [
            "{streak_days} sunny {days} in a row, starting today. A proper stretch of light.",
            "The forecast is generous: {streak_days} {days} of sunshine ahead. Something to plan around.",
            "Sun today, tomorrow and beyond - {streak_days} {days} of it. Streaks like this deserve to be used.",
            "{streak_days} {days} of sunshine in a row, starting today. Good weather to get used to.",
            "{streak_days} {days} of sun in a row from today. Plans for outside can be made with confidence.",
        ],
        "de": [
            "{streak_days} sonnige {days} am Stück, ab heute. Eine richtige Schönwetterphase.",
            "Die Vorhersage ist grosszügig: {streak_days} {days} Sonne liegen vor dir. Da lässt sich etwas planen.",
            "Sonne heute, morgen und darüber hinaus - {streak_days} {days} lang. So eine Serie will genutzt werden.",
            "{streak_days} {days} Sonnenschein am Stück, ab heute. Daran kann man sich gewöhnen.",
            "{streak_days} {days} Sonne am Stück ab heute. Pläne für draussen kann man jetzt getrost machen.",
        ],
    },

    # {sun_from} {sun_to} {sun_hours} {hours}
    "sun_window": {
        "en": [
            "The sun comes out today, most likely between {sun_from} and {sun_to} o'clock. A good time to go outside.",
            "If you can choose when to go out today, choose {sun_from} to {sun_to} o'clock. Nearly all of the day's sun falls in that time.",
            "A dull day with one bright spot: between {sun_from} and {sun_to} o'clock the sun is most likely to come through.",
        ],
        "de": [
            "Heute zeigt sich die Sonne, am ehesten zwischen {sun_from} und {sun_to} Uhr. Eine gute Zeit, um hinauszugehen.",
            "Wenn du dir heute aussuchen kannst, wann du hinausgehst, nimm {sun_from} bis {sun_to} Uhr. Dann scheint fast die ganze Sonne des Tages.",
            "Ein trüber Tag mit einem hellen Moment: Zwischen {sun_from} und {sun_to} Uhr kommt die Sonne am ehesten durch.",
        ],
    },

    # {sun_hours} {hours}
    "some_sun": {
        "en": [
            "Even today the sun gets through for about {sun_hours} {hours}. It is still there.",
            "Not a bright day, but one with around {sun_hours} {hours} of sun. Keep an eye out for the gaps.",
            "The sun is not gone, it is just taking breaks: it shines for about {sun_hours} {hours} today, between the clouds.",
            "A grey day with gaps in it: about {sun_hours} {hours} of sun will get through.",
            "Even on a day like this, the sun shines for about {sun_hours} {hours}. Look up now and then.",
            "The sun shows itself for about {sun_hours} {hours} today. When the room brightens, step outside for a moment.",
            "Not all grey today: the sun shines for about {sun_hours} {hours}. That is enough for a coffee by the window.",
            "There is room for around {sun_hours} {hours} of sun between the clouds today.",
        ],
        "de": [
            "Selbst heute kommt die Sonne rund {sun_hours} {hours} durch. Sie ist noch da.",
            "Kein heller Tag, aber einer mit etwa {sun_hours} {hours} Sonne. Achte auf die Lücken.",
            "Die Sonne ist nicht weg, sie macht nur Pausen: Rund {sun_hours} {hours} scheint sie heute zwischen den Wolken.",
            "Ein grauer Tag mit Lücken: Für etwa {sun_hours} {hours} kommt die Sonne durch.",
            "Selbst an so einem Tag scheint die Sonne rund {sun_hours} {hours} lang. Schau ab und zu hinauf.",
            "Für rund {sun_hours} {hours} zeigt sich heute die Sonne. Wenn es im Zimmer hell wird, geh kurz hinaus.",
            "Nicht nur grau heute: Etwa {sun_hours} {hours} lang scheint die Sonne. Das reicht für einen Kaffee am Fenster.",
            "Zwischen den Wolken ist heute Platz für rund {sun_hours} {hours} Sonne.",
        ],
    },

    # (none)
    "weekend_sunny": {
        "en": [
            "The weekend looks sunny, both days. Keep some time free for being outside.",
            "Saturday and Sunday both have sun in the forecast. Good timing.",
            "Something for the weekend: sunshine on both days.",
            "Saturday or Sunday for the trip? Either will do: sun is forecast for both.",
            "Both weekend days look sunny. Good for a longer walk, or a train ride somewhere with a view.",
        ],
        "de": [
            "Das Wochenende sieht sonnig aus, an beiden Tagen. Halt dir etwas Zeit für draussen frei.",
            "Samstag und Sonntag haben beide Sonne in der Vorhersage. Das trifft sich gut.",
            "Etwas fürs Wochenende: Sonnenschein an beiden Tagen.",
            "Ausflug am Samstag oder am Sonntag? Es geht beides: Für beide Tage ist Sonne angesagt.",
            "Beide Wochenendtage sehen sonnig aus. Gut für einen längeren Spaziergang oder eine Zugfahrt an einen Ort mit Aussicht.",
        ],
    },

    # -- nature, tied to measurements -----------------------------------------

    # {temp_high}
    "bees": {
        "en": [
            "Up to {temp_high} and sunny: warm enough for the first bees. Watch the crocuses and willow catkins.",
            "{temp_high} and sun today - the first bumblebee queens are out looking for nest sites.",
            "Bee weather: {temp_high} and sunshine. The first ones are working the early flowers.",
            "{temp_high} and sun: honeybees leave the hive from about ten degrees. Today they are flying.",
            "Warm enough to fly: at {temp_high} and in sunshine, the first bees and hoverflies visit the hazel and the snowdrops.",
        ],
        "de": [
            "Bis {temp_high} und sonnig: warm genug für die ersten Bienen. Schau bei den Krokussen und Weidenkätzchen.",
            "{temp_high} und Sonne heute - die ersten Hummelköniginnen suchen nach Nistplätzen.",
            "Bienenwetter: {temp_high} und Sonnenschein. Die ersten fliegen schon die frühen Blüten an.",
            "{temp_high} und Sonne: Ab etwa zehn Grad verlassen die Honigbienen den Stock. Heute fliegen sie.",
            "Warm genug zum Fliegen: Bei {temp_high} und Sonne besuchen die ersten Bienen und Schwebfliegen Hasel und Schneeglöckchen.",
        ],
    },

    # (none)
    "toads": {
        "en": [
            "Mild and wet: on evenings like this the toads set off for their ponds. Watch the roads near water.",
            "Above five degrees and raining - toad migration weather. In many places volunteers carry them across the roads.",
            "Mild, damp weather. On evenings like this, frogs and toads move to the water where they once hatched.",
            "Mild and damp today. If it stays that way after dark, frogs and toads set off for their spawning ponds.",
            "Rain and mild air: amphibian weather. Drive slowly near ponds and woods tonight.",
        ],
        "de": [
            "Mild und nass: An solchen Abenden machen sich die Kröten auf den Weg zu ihren Teichen. Vorsicht auf Strassen in Wassernähe.",
            "Über fünf Grad und Regen - Krötenwanderwetter. Vielerorts tragen Freiwillige sie über die Strassen.",
            "Mildes, feuchtes Wetter. An solchen Abenden wandern Frösche und Kröten zu dem Gewässer, in dem sie einst geschlüpft sind.",
            "Mild und feucht heute. Bleibt es am Abend so, machen sich Frösche und Kröten auf den Weg zu ihren Laichgewässern.",
            "Regen und milde Luft: Amphibienwetter. Fahr heute Abend langsam, wenn du an Weihern und Wäldern vorbeikommst.",
        ],
    },

    # (none) - rare on purpose, see POLLEN_EVERY_DAYS in uplift_engine
    "pollen.alder": {
        "en": [
            "Alder pollen is in the air. Hard on hay fever, but a sure sign: the trees have started their spring.",
            "The alders are flowering, and their pollen is in the air today. For the trees, spring has begun.",
        ],
        "de": [
            "Erlenpollen sind in der Luft. Mühsam für alle mit Heuschnupfen, aber ein sicheres Zeichen: Die Bäume haben mit dem Frühling begonnen.",
            "Die Erlen blühen, und ihre Pollen sind heute in der Luft. Für die Bäume hat der Frühling angefangen.",
        ],
    },
    "pollen.birch": {
        "en": [
            "Birch pollen is flying. Sorry, hay fever sufferers - but the birches are in full spring.",
            "The birches are in flower; their pollen is in the air today. Spring is well and truly here.",
        ],
        "de": [
            "Birkenpollen fliegen. Pech für Allergiker - aber die Birken sind mitten im Frühling.",
            "Die Birken blühen, ihre Pollen sind heute in der Luft. Der Frühling ist endgültig da.",
        ],
    },
    "pollen.grass": {
        "en": [
            "Grass pollen in the air: the meadows are in full flower. Early summer has arrived.",
            "The grasses are flowering - you can measure it in the air. The meadows are at their tallest.",
        ],
        "de": [
            "Gräserpollen in der Luft: Die Wiesen stehen in voller Blüte. Der Frühsommer ist da.",
            "Die Gräser blühen - messbar in der Luft. Die Wiesen sind jetzt am höchsten.",
        ],
    },

    # -- customs, Zurich and Aargau only --------------------------------------

    # {days_until} {when} {days} {days_dat}
    "custom.sechselaeuten_soon": {
        "en": [
            "Sechseläuten is {when}. Then the Böögg burns, and winter with him.",
            "{days_until} more {days} until Sechseläuten. Zurich gets ready to burn winter in effigy.",
            "Sechseläuten {when}: the guilds are polishing their costumes, and the snowman's days are numbered.",
        ],
        "de": [
            "Sechseläuten ist {when}. Dann brennt der Böögg, und mit ihm der Winter.",
            "Noch {days_until} {days} bis zum Sechseläuten. Zürich macht sich bereit, den Winter zu verbrennen.",
            "Sechseläuten {when}: Die Zünfte putzen ihre Kostüme, und die Tage des Schneemanns sind gezählt.",
        ],
    },
    "custom.sechselaeuten": {
        "en": [
            "Today is Sechseläuten. At six the Böögg burns - and the faster his head explodes, the better the summer, so they say.",
            "Sechseläuten in Zurich: the guilds parade, and at six o'clock winter goes up in smoke on the Sechseläutenplatz.",
            "Böögg day. However long his head takes to go off, winter is officially over in Zurich tonight.",
        ],
        "de": [
            "Heute ist Sechseläuten. Um sechs brennt der Böögg - und je schneller sein Kopf explodiert, desto schöner der Sommer, sagt man.",
            "Sechseläuten in Zürich: Die Zünfte ziehen durch die Stadt, und um sechs Uhr geht der Winter auf dem Sechseläutenplatz in Rauch auf.",
            "Böögg-Tag. Egal wie lange es dauert, bis sein Kopf knallt: Heute Abend ist der Winter in Zürich offiziell vorbei.",
        ],
    },
    "custom.knabenschiessen": {
        "en": [
            "Knabenschiessen weekend in Zurich: young sharpshooters at the Albisgütli, and the big fair around them.",
            "It is Knabenschiessen. The Albisgütli fair is on - one of Zurich's best late-summer traditions.",
            "Knabenschiessen in Zurich. The name says boys, but girls have been taking part since 1991.",
        ],
        "de": [
            "Knabenschiessen-Wochenende in Zürich: die jungen Schützinnen und Schützen im Albisgütli, und rundherum die grosse Chilbi.",
            "Es ist Knabenschiessen. Die Chilbi im Albisgütli läuft - eine der schönsten Zürcher Spätsommertraditionen.",
            "Knabenschiessen in Zürich. Der Name ist alt, doch seit 1991 schiessen auch die Mädchen mit.",
        ],
    },
    "custom.samichlaus": {
        "en": [
            "6 December, Samichlaus. Time for mandarins, nuts and gingerbread, ideally all at once.",
            "Samichlaus day. Somewhere tonight a child is reciting a verse in exchange for peanuts and a Grittibänz.",
            "It is Samichlaus. It gets dark early today, just right for the lanterns and the bells.",
        ],
        "de": [
            "6. Dezember, Samichlaus. Zeit für Mandarinen, Nüsse und Lebkuchen, am besten alles zusammen.",
            "Samichlaus-Tag. Irgendwo sagt heute Abend ein Kind ein Versli auf, für Erdnüsse und einen Grittibänz.",
            "Es ist Samichlaus. Heute wird es früh dunkel, genau richtig für die Laternen und Glocken.",
        ],
    },
    "custom.christmas_markets": {
        "en": [
            "The Christmas markets are open: mulled wine, roasted almonds and a lot of light against a lot of dark.",
            "Christmas market season. In the darkest weeks of the year, the streets are lit up most beautifully.",
            "Lights strung over the streets, stalls on the squares. This is how a town answers the long nights.",
            "The Christmas markets are on. In cold air the smell of roasted chestnuts and mulled wine carries a long way.",
            "The Christmas markets are open. They look their best just after sunset, while the sky is still deep blue.",
        ],
        "de": [
            "Die Weihnachtsmärkte sind offen: Glühwein, gebrannte Mandeln und viel Licht gegen viel Dunkel.",
            "Weihnachtsmarkt-Zeit. In den dunkelsten Wochen des Jahres leuchten die Gassen am schönsten.",
            "Lichterketten über den Gassen, Stände auf den Plätzen. So antwortet eine Stadt auf die langen Nächte.",
            "Die Weihnachtsmärkte laufen. In der kalten Luft trägt der Duft von Marroni und Glühwein weit.",
            "Die Weihnachtsmärkte sind offen. Am schönsten sind sie kurz nach Sonnenuntergang, wenn der Himmel noch tiefblau ist.",
        ],
    },
}


# ===== Nature =====
#
# The companion line: region -> month -> weather tag -> language. "any" holds
# on every day of the month, "early" up to the 15th and "late" from the 16th;
# the other tags only when that weather is measured today (see _conditions in
# uplift_engine), and then on one day in three:
#   sunny, grey, wet, frost, snow, cold (3°C or less),
#   warm (15°C and up, from May to September 20°C)
#
# "alpine" is from about 800 m up. Spring comes weeks later there, snow
# stays, and the valley is something you look down on.

NATURE = {
    "lowland": {
        1: {
            "any": {
                "en": [
                    "The hazel catkins are getting longer and looser. On mild January days the first of them turn yellow.",
                    "On milder mornings the great tits start up again: two notes, over and over, like a squeaky pump.",
                    "Robins sing from bare branches, holding their ground through the winter.",
                    "Buzzards are easy to spot now, sitting on fence posts and bare trees, waiting for mice.",
                    "Moss and lichen glow green on walls and tree trunks - winter is their season.",
                    "Witch hazel is flowering in gardens - yellow threads on bare twigs, in the middle of winter.",
                    "Wrens sing all winter from the hedges - a huge voice for a tiny bird.",
                    "Foxes bark at night around now, short and hoarse. January is their mating season.",
                    "Goosanders, tufted ducks and coots winter on the lakes in their thousands.",
                    "Fieldfares often work through the orchards, picking at the last fallen apples.",
                    "Velvet shank grows in orange-brown clusters on dead wood - one of the few mushrooms that come up in the middle of winter.",
                    "Squirrels chase each other in spirals around the trunks. Their mating season starts in midwinter.",
                    "Roe deer stand out in the open fields in small groups now, in their thick grey-brown winter coats.",
                    "Rose hips still hang red in the bare hedges - a late store for thrushes and finches.",
                    "Black-headed gulls sit in rows on the railings by lake and river. In winter their heads are white, with a dark spot behind the eye.",
                    "Red kites circle over the fields - more and more of them stay here all winter.",
                    "Without leaves you really see the bark - the deep furrows of the oak, the smooth grey of the beech.",
                    "House sparrows chatter from inside the garden hedges - a whole flock, loud and hardly visible.",
                ],
                "de": [
                    "Die Haselkätzchen werden länger und lockerer. An milden Januartagen färben sich die ersten gelb.",
                    "An milden Morgen legen die Kohlmeisen wieder los: zwei Töne, immer wieder, wie eine quietschende Pumpe.",
                    "Rotkehlchen singen von kahlen Ästen und halten ihr Revier durch den Winter.",
                    "Auf Zaunpfählen und kahlen Bäumen sitzen jetzt gut sichtbar die Mäusebussarde und warten auf Mäuse.",
                    "Moos und Flechten leuchten grün an Mauern und Stämmen - der Winter ist ihre Saison.",
                    "In den Gärten blüht die Zaubernuss - gelbe Fäden an kahlen Zweigen, mitten im Winter.",
                    "Zaunkönige singen den ganzen Winter aus den Hecken - eine riesige Stimme für einen winzigen Vogel.",
                    "Nachts bellen jetzt die Füchse, kurz und heiser. Im Januar ist ihre Paarungszeit.",
                    "Gänsesäger, Reiherenten und Blässhühner überwintern zu Tausenden auf den Seen.",
                    "Wacholderdrosseln suchen oft die Obstgärten ab und picken an den letzten liegengebliebenen Äpfeln.",
                    "Samtfussrüblinge wachsen in orangebraunen Büscheln auf totem Holz - einer der wenigen Pilze, die mitten im Winter kommen.",
                    "Eichhörnchen jagen sich in Spiralen um die Stämme. Ihre Paarungszeit beginnt mitten im Winter.",
                    "Rehe stehen jetzt in kleinen Gruppen auf den offenen Feldern, im dichten graubraunen Winterfell.",
                    "Hagebutten hängen noch rot in den kahlen Hecken - ein später Vorrat für Drosseln und Finken.",
                    "Lachmöwen sitzen aufgereiht auf den Geländern an See und Fluss. Im Winter ist ihr Kopf weiss, mit einem dunklen Fleck hinter dem Auge.",
                    "Rotmilane kreisen über den Feldern - immer mehr von ihnen bleiben den ganzen Winter hier.",
                    "Ohne Laub sieht man die Rinde richtig - die tiefen Furchen der Eiche, das glatte Grau der Buche.",
                    "Aus den Gartenhecken tschilpen die Spatzen - ein ganzer Trupp, laut und kaum zu sehen.",
                ],
            },
            "late": {
                "en": ["The first snowdrops are coming up in sheltered corners of gardens and parks."],
                "de": ["In geschützten Ecken von Gärten und Parks kommen die ersten Schneeglöckchen."],
            },
            "frost": {
                "en": ["There is hoarfrost on twigs and spider webs in the morning. Look closely before it melts.",
                       "There is ice on the puddles, and the grass crunches under your shoes."],
                "de": ["Am Morgen liegt Reif auf Zweigen und Spinnennetzen. Schau genau hin, bevor er taut.",
                       "Auf den Pfützen liegt Eis, und das Gras knirscht unter den Schuhen."],
            },
            "sunny": {
                "en": ["On sun-warmed walls the odd fly or ladybird comes out to bask.",
                       "In the low sun the bare treetops glow gold, every twig sharply drawn."],
                "de": ["An sonnenwarmen Mauern sonnt sich die eine oder andere Fliege, manchmal auch ein Marienkäfer.",
                       "In der tiefen Sonne leuchten die kahlen Baumkronen golden, jeder Zweig scharf gezeichnet."],
            },
            "snow": {
                "en": ["Fresh snow shows who was out last night: fox, hare, deer and birds all leave their tracks.",
                       "Fresh snow swallows sound. Streets and woods are noticeably quieter under it."],
                "de": ["Frischer Schnee zeigt, wer letzte Nacht unterwegs war: Fuchs, Hase, Reh und Vögel hinterlassen ihre Spuren.",
                       "Frischer Schnee schluckt den Schall. Strassen und Wälder sind darunter spürbar stiller."],
            },
            "grey": {
                "en": ["On still grey days sound carries a long way - a distant bell, a train, a crow.",
                       "In flat grey light the yellow lichens on the bare branches stand out - whole twigs coated in them."],
                "de": ["An stillen grauen Tagen trägt der Schall weit - eine ferne Glocke, ein Zug, eine Krähe.",
                       "Im flachen grauen Licht fallen die gelben Flechten an den kahlen Ästen auf - ganze Zweige sind davon überzogen."],
            },
            "wet": {
                "en": ["Rain leaves pools in the fields, and gulls come to stand in them, far from any lake.",
                       "After rain a row of drops hangs from every bare twig. Up close, each one shows the world upside down."],
                "de": ["Der Regen lässt Pfützen auf den Feldern stehen, und Möwen stellen sich hinein, weit weg von jedem See.",
                       "Nach dem Regen hängt an jedem kahlen Zweig eine Reihe Tropfen. Von nahem steht in jedem die Umgebung auf dem Kopf."],
            },
            "cold": {
                "en": ["In the cold the bullfinches sit puffed up in the hedges - the males bright red among the bare twigs.",
                       "In this cold you can see breath: your own, the dogs', and that of the horses out in the fields."],
                "de": ["In der Kälte sitzen die Gimpel aufgeplustert in den Hecken - die Männchen leuchtend rot zwischen den kahlen Zweigen.",
                       "Bei dieser Kälte sieht man den Atem: den eigenen, den der Hunde und den der Pferde auf der Weide."],
            },
        },
        2: {
            "any": {
                "en": [
                    "The hazels are full of yellow catkins, and the alders along the streams are following.",
                    "Blackbirds are singing from the rooftops again around now.",
                    "Winter aconites and snowdrops flower in gardens and parks as soon as the ground has thawed.",
                    "Rooks and jackdaws are pairing up and inspecting last year's nests.",
                    "Woodpeckers are drumming. In the bare woods the sound carries a long way.",
                    "Buds are visibly swelling; the horse chestnut buds are already fat and sticky.",
                    "Crocus tips and the first leaves of the daffodils are pushing through.",
                    "Willow buds are splitting, showing the silver fur underneath.",
                    "Along the streams the dogwood twigs glow red and the willows yellow - brightest now, just before the leaves.",
                    "Nuthatches whistle loudly from the trunks and walk down them head first - the only bird here that can.",
                    "The ivy berries are ripening black - late food, when the other berries are long gone.",
                    "The first black-headed gulls by lake and river are wearing their chocolate-brown hoods again.",
                    "The mallards have long since paired up; the drakes in full colour do not leave their females' side.",
                    "Fresh molehills appear in the meadows wherever the ground is soft enough to dig again.",
                    "The first starlings are back around now, whistling and clicking from aerials and rooftops.",
                    "On mild middays the first honeybees fly out and work through the snowdrops and winter aconites.",
                    "Elder is one of the first shrubs to break bud - small green leaf tips on the grey twigs.",
                ],
                "de": [
                    "Die Haselsträucher hängen voller gelber Kätzchen, und an den Bächen folgen die Erlen.",
                    "Die Amseln singen um diese Zeit wieder von den Dächern.",
                    "In Gärten und Parks blühen Winterlinge und Schneeglöckchen, sobald der Boden aufgetaut ist.",
                    "Saatkrähen und Dohlen finden sich paarweise und begutachten die alten Nester.",
                    "Die Spechte trommeln. Im kahlen Wald trägt der Klang weit.",
                    "Die Knospen schwellen sichtbar; die der Rosskastanie sind schon dick und klebrig.",
                    "Krokusspitzen und die ersten Blätter der Osterglocken stossen durch.",
                    "Die Knospen der Salweide platzen auf und zeigen das silberne Fell darunter.",
                    "An den Bächen leuchten die Zweige des Hartriegels rot und die der Weiden gelb - am kräftigsten jetzt, kurz vor dem Laub.",
                    "Kleiber pfeifen laut von den Stämmen und laufen sie kopfvoran hinunter - als einziger Vogel hier.",
                    "Die Efeubeeren werden reif und schwarz - späte Nahrung, wenn die anderen Beeren längst weg sind.",
                    "Die ersten Lachmöwen an See und Fluss tragen wieder ihre schokoladenbraune Kapuze.",
                    "Die Stockenten sind längst verpaart; die Erpel im Prachtkleid weichen ihren Weibchen nicht von der Seite.",
                    "Auf den Wiesen tauchen frische Maulwurfshügel auf, überall dort, wo der Boden wieder weich genug zum Graben ist.",
                    "Um diese Zeit sind die ersten Stare zurück und pfeifen und schnalzen von Antennen und Dachfirsten.",
                    "An milden Mittagen fliegen die ersten Honigbienen aus und suchen Schneeglöckchen und Winterlinge ab.",
                    "Der Holunder treibt als einer der ersten Sträucher aus - kleine grüne Blattspitzen an den grauen Zweigen.",
                ],
            },
            "late": {
                "en": ["The first song thrushes are singing again - each phrase two or three times over.",
                       "The first skylarks are back, singing high over the bare fields."],
                "de": ["Die ersten Singdrosseln singen wieder - jede Strophe zwei- oder dreimal hintereinander.",
                       "Die ersten Feldlerchen sind zurück und singen hoch über den kahlen Feldern."],
            },
            "sunny": {
                "en": ["On sunny afternoons the first brimstone butterflies can be out - they overwinter as adults."],
                "de": ["An sonnigen Nachmittagen kann schon der Zitronenfalter fliegen - er überwintert als Falter."],
            },
            "wet": {
                "en": ["Where the ground is no longer frozen, the rain brings back the smell of earth.",
                       "Wet bark turns dark and the moss on it glows - the trunks look freshly painted."],
                "de": ["Wo der Boden nicht mehr gefroren ist, riecht es nach dem Regen wieder nach Erde.",
                       "Nasse Rinde wird dunkel, das Moos darauf leuchtet - die Stämme sehen aus wie frisch gestrichen."],
            },
            "frost": {
                "en": ["Frost on the snowdrops - they droop in the cold and stand up again by midday."],
                "de": ["Frost auf den Schneeglöckchen - sie lassen in der Kälte die Köpfe hängen und stehen bis Mittag wieder auf."],
            },
            "snow": {
                "en": ["Snow on the first flowers: the snowdrops have seen this before and will be fine."],
                "de": ["Schnee auf den ersten Blüten: Die Schneeglöckchen kennen das und überstehen es."],
            },
            "grey": {
                "en": ["The mistle thrush sings from the highest treetop even on dull days. Weather does not bother it.",
                       "Under an overcast sky the lichens and mosses on the trunks show their colours best."],
                "de": ["Die Misteldrossel singt auch an trüben Tagen von der höchsten Baumspitze. Das Wetter kümmert sie nicht.",
                       "Unter bedecktem Himmel zeigen Flechten und Moose an den Stämmen ihre Farben am besten."],
            },
            "cold": {
                "en": ["The cold brings more guests to the feeders - sometimes bramblings from the north among them.",
                       "On cold nights wrens sleep huddled together, sometimes a dozen of them in one nest box."],
                "de": ["Die Kälte bringt mehr Gäste ans Futterhaus - manchmal sind Bergfinken aus dem Norden darunter.",
                       "In kalten Nächten schlafen Zaunkönige eng aneinander, manchmal ein Dutzend in einem einzigen Nistkasten."],
            },
        },
        3: {
            "any": {
                "en": [
                    "On mild days the first bumblebees hum low over the ground: queens looking for an abandoned mouse hole to nest in.",
                    "The migrating birds are on their way north. Cranes are often heard before they are seen.",
                    "Wild garlic is coming up in the damp woods. You smell it before you see it.",
                    "Blackbirds sing before sunrise now - the dawn chorus is filling out.",
                    "Coltsfoot flowers on bare banks and verges - yellow before a single leaf.",
                    "The willows are full of catkins, and on mild days they hum with bees.",
                    "White storks are returning to their nests.",
                    "Cornelian cherry is in flower - small yellow tufts on bare twigs, long before the leaves.",
                    "Lungwort is coming into flower in the woods - the blossoms open pink and turn blue.",
                    "Out on the open fields the hares are chasing each other - sometimes several in a row.",
                    "The first primroses flower along wood edges and banks, pale yellow against last year's leaves.",
                    "Great crested grebes face each other on the lake and shake their heads - their courtship is under way.",
                    "Magpies carry twigs up into the treetops. Their nest gets a roof of branches.",
                    "Daffodils are opening in the gardens, first along the sunny house walls.",
                    "Sweet violets flower along hedges and paths. You have to bend down to smell them.",
                    "Buzzards circle in pairs high over the woods, calling - their display flights have begun.",
                    "The first white wagtails are back, running across squares and rooftops with bobbing tails.",
                ],
                "de": [
                    "An milden Tagen brummen die ersten Hummeln dicht über dem Boden: Königinnen, die ein verlassenes Mauseloch für ihr Nest suchen.",
                    "Die Zugvögel sind auf dem Weg nach Norden. Kraniche hört man oft, bevor man sie sieht.",
                    "In feuchten Wäldern kommt der Bärlauch. Man riecht ihn, bevor man ihn sieht.",
                    "Die Amseln singen jetzt vor Sonnenaufgang - das Morgenkonzert wird voller.",
                    "Huflattich blüht an kahlen Böschungen und Wegrändern - gelb, bevor ein einziges Blatt da ist.",
                    "Die Weiden sind voller Kätzchen, und an milden Tagen summt es darin vor Bienen.",
                    "Die Weissstörche kehren zu ihren Horsten zurück.",
                    "Die Kornelkirsche blüht - kleine gelbe Büschel an kahlen Zweigen, lange vor den Blättern.",
                    "Im Wald blüht das Lungenkraut auf - die Blüten öffnen sich rosa und werden blau.",
                    "Auf den offenen Feldern jagen sich die Feldhasen - manchmal mehrere hintereinander.",
                    "Die ersten Schlüsselblumen blühen an Waldrändern und Böschungen, blassgelb vor dem Laub vom letzten Jahr.",
                    "Auf dem See stehen sich die Haubentaucher gegenüber und schütteln die Köpfe - ihre Balz ist im Gang.",
                    "Elstern tragen Zweige in die Baumkronen. Ihr Nest bekommt ein Dach aus Ästen.",
                    "In den Gärten gehen die Osterglocken auf, zuerst an den sonnigen Hauswänden.",
                    "An Hecken und Wegrändern blühen die Veilchen. Man muss sich bücken, um sie zu riechen.",
                    "Mäusebussarde kreisen paarweise hoch über dem Wald und rufen - ihre Balzflüge haben begonnen.",
                    "Die ersten Bachstelzen sind zurück und trippeln mit wippendem Schwanz über Plätze und Dächer.",
                ],
            },
            "early": {
                "en": ["Crocuses are in flower in parks and front gardens. On mild days there are bees in them."],
                "de": ["In Parks und Vorgärten blühen die Krokusse. An milden Tagen sitzen Bienen darin."],
            },
            "late": {
                "en": ["The blackthorn flowers white along the field edges, before it has any leaves.",
                       "The chiffchaffs are back, calling their own name from the treetops.",
                       "Wood anemones flower on the forest floor, as long as no leaves above take the light.",
                       "The black redstarts are back, singing from the roof ridges."],
                "de": ["An den Feldrändern blüht die Schlehe, ganz weiss und noch ohne Blätter.",
                       "Die Zilpzalpe sind zurück und rufen ihren eigenen Namen aus den Baumkronen.",
                       "Am Waldboden blühen die Buschwindröschen, solange noch kein Laub das Licht wegnimmt.",
                       "Die Hausrotschwänze sind zurück und singen von den Dachfirsten."],
            },
            "sunny": {
                "en": ["In the sun the first lizards come out onto warm stones.",
                       "In the sun the first small tortoiseshells and peacock butterflies are flying - they spent the winter as adults.",
                       "In the sun the firebugs gather at the foot of the lime trees - red and black, packed close together."],
                "de": ["An der Sonne kommen die ersten Eidechsen auf warme Steine.",
                       "An der Sonne fliegen die ersten Kleinen Füchse und Tagpfauenaugen - sie haben als Falter überwintert.",
                       "An der Sonne sammeln sich die Feuerwanzen am Fuss der Linden - rot und schwarz, dicht an dicht."],
            },
            "wet": {
                "en": ["Mild rain brings the frogs to the ponds - listen for them in the evening.",
                       "After rain the earthworms come up, and the blackbirds work the wet lawns for them."],
                "de": ["Milder Regen bringt die Frösche an die Teiche - hör abends hin.",
                       "Nach dem Regen kommen die Regenwürmer herauf, und die Amseln suchen die nassen Rasen nach ihnen ab."],
            },
            "frost": {
                "en": ["Frost in March: the grass is white in the morning, and by midday there is usually no trace of it."],
                "de": ["Frost im März: Am Morgen ist das Gras weiss, und bis zum Mittag ist davon meist nichts mehr zu sehen."],
            },
            "warm": {
                "en": ["Fifteen degrees and more: the first T-shirt of the year is a possibility.",
                       "In this warmth the mason bees hatch and hover around wall cracks and bee hotels."],
                "de": ["Fünfzehn Grad und mehr: warm genug für das erste T-Shirt des Jahres.",
                       "Bei dieser Wärme schlüpfen die Mauerbienen und schwirren vor Mauerritzen und Bienenhotels."],
            },
            "grey": {
                "en": ["Even on a dull day there is singing from every hedge now - robin, dunnock, wren."],
                "de": ["Auch an einem trüben Tag singt es jetzt aus jeder Hecke - Rotkehlchen, Heckenbraunelle, Zaunkönig."],
            },
            "snow": {
                "en": ["Snow on the crocuses: they close up and open again as soon as it melts."],
                "de": ["Schnee auf den Krokussen: Sie schliessen sich und gehen wieder auf, sobald er taut."],
            },
        },
        4: {
            "any": {
                "en": [
                    "The fruit trees flower one after another: first the cherries, then the pears, then the apples.",
                    "First the birches come into leaf, then the beeches. The new leaves are so thin that light shines through them.",
                    "Swallows are arriving back at last year's nesting sites.",
                    "Cowslips and wood anemones carpet the edges of the woods.",
                    "Blackcaps are back - a rich, fluting song from every thicket.",
                    "Wild cherries flower white along the forest edges before the woods turn green.",
                    "The tadpoles have hatched in the ponds and crowd black in the shallow water at the edge.",
                    "Cuckooflowers are out on the damp meadows, pale lilac above the grass.",
                    "Sparrows carry straw and feathers under the roof tiles. They are building their nests.",
                ],
                "de": [
                    "Die Obstbäume blühen der Reihe nach: zuerst die Kirschen, dann die Birnen, dann die Äpfel.",
                    "Zuerst treiben die Birken aus, dann die Buchen. Die jungen Blätter sind so dünn, dass das Licht hindurchscheint.",
                    "Die Schwalben kommen an den Nistplätzen vom Vorjahr wieder an.",
                    "Schlüsselblumen und Buschwindröschen bedecken die Waldränder.",
                    "Die Mönchsgrasmücken sind zurück - ein voller, flötender Gesang aus jedem Gebüsch.",
                    "Die Vogelkirschen blühen weiss an den Waldrändern, bevor der Wald grün wird.",
                    "In den Teichen sind die Kaulquappen geschlüpft und drängen sich schwarz im flachen Wasser am Rand.",
                    "Auf feuchten Wiesen blüht das Wiesenschaumkraut, blasslila über dem Gras.",
                    "Die Spatzen tragen Halme und Federn unter die Dachziegel. Sie bauen ihre Nester.",
                ],
            },
            "early": {
                "en": ["The forsythias flower bright yellow in the gardens, before they have a single leaf."],
                "de": ["Die Forsythien blühen knallgelb in den Gärten, noch bevor sie ein einziges Blatt haben."],
            },
            "late": {
                "en": ["The dandelions turn whole meadows yellow.",
                       "The cuckoo can be heard again now in some places."],
                "de": ["Der Löwenzahn färbt ganze Wiesen gelb.",
                       "Mancherorts hört man jetzt wieder den Kuckuck."],
            },
            "sunny": {
                "en": ["Sunny April afternoons bring out the first orange-tip butterflies along the hedges."],
                "de": ["Sonnige Aprilnachmittage locken die ersten Aurorafalter an die Hecken."],
            },
            "wet": {
                "en": ["April rain: everything green grows a little faster for it, almost fast enough to watch."],
                "de": ["Aprilregen: Alles Grüne wächst dadurch ein wenig schneller, fast zum Zuschauen."],
            },
            "warm": {
                "en": ["Warm enough to eat outside. The first evening on a terrace is one of the year's small events."],
                "de": ["Warm genug, um draussen zu essen. Der erste Abend auf einer Terrasse ist eines der kleinen Ereignisse des Jahres."],
            },
        },
        5: {
            "any": {
                "en": [
                    "The first painted ladies arrive from the south in May. Some of these butterflies have flown across the Mediterranean.",
                    "May evenings stay light past nine. Use them.",
                    "The tits bring a caterpillar to the nest box every few minutes. One brood needs thousands of them.",
                    "The meadows are in flower before the first hay cut - buttercups, sage, ox-eye daisies.",
                    "Hawthorn first, then dog rose and elder: the hedges flower one after another.",
                    "Young blackbirds and sparrows are out of the nest, begging loudly in the bushes.",
                    "Woodruff flowers white in the beech woods. It only smells strongly once it wilts.",
                    "Ducklings swim along the shore behind their mother, close together.",
                ],
                "de": [
                    "Im Mai kommen die ersten Distelfalter aus dem Süden an. Manche dieser Schmetterlinge sind über das Mittelmeer geflogen.",
                    "Maiabende bleiben bis nach neun hell. Nutz sie.",
                    "Die Meisen bringen alle paar Minuten eine Raupe zum Nistkasten. Eine Brut braucht Tausende davon.",
                    "Die Wiesen blühen vor dem ersten Heuschnitt - Hahnenfuss, Salbei, Margeriten.",
                    "Zuerst der Weissdorn, dann Hundsrose und Holunder: Die Hecken blühen eine nach der anderen.",
                    "Junge Amseln und Spatzen sind ausgeflogen und betteln laut in den Büschen.",
                    "Im Buchenwald blüht weiss der Waldmeister. Sein Duft kommt erst richtig, wenn er welkt.",
                    "Am Ufer schwimmen Entenküken dicht hinter ihrer Mutter her.",
                ],
            },
            "early": {
                "en": ["The swifts are coming back. In the evening they race screaming around the rooftops.",
                       "You can smell the lilac from across the street now.",
                       "The horse chestnuts are in flower. A yellow spot in the blossom shows the bees there is nectar; later it turns red."],
                "de": ["Die Mauersegler kommen zurück. Am Abend jagen sie schreiend um die Dächer.",
                       "Den Flieder riecht man jetzt über die Strasse hinweg.",
                       "Die Rosskastanien blühen. Ein gelber Fleck in der Blüte zeigt den Bienen, dass es Nektar gibt; später wird er rot."],
            },
            "late": {
                "en": ["The elder is coming into flower along the hedges, and in the evening its scent hangs in the air."],
                "de": ["An den Hecken geht der Holunder auf, und am Abend hängt sein Duft in der Luft."],
            },
            "sunny": {
                "en": ["On warm May evenings you can sometimes hear cockchafers buzzing around the treetops."],
                "de": ["An warmen Maiabenden hört man manchmal Maikäfer um die Baumkronen brummen."],
            },
            "wet": {
                "en": ["After a May shower the whole garden smells green."],
                "de": ["Nach einem Mairegen riecht der ganze Garten grün."],
            },
            "warm": {
                "en": ["Warm evenings, and the first swims in the lake for the brave."],
                "de": ["Warme Abende, und für die Mutigen die ersten Bäder im See."],
            },
        },
        6: {
            "any": {
                "en": [
                    "The swifts are feeding their young under the roofs. In the evening they race past the houses in groups.",
                    "Roses are at their peak. Stop and smell them.",
                    "Bees work late into the evening on long June days.",
                    "It is haymaking time; the smell drifts over whole villages.",
                    "The cherries are getting ripe. Blackbirds and starlings are the first to notice.",
                    "House martins collect mud at the puddles and build their nests from it, one small ball at a time.",
                    "After dark you can hear hedgehogs snuffling and rustling in the garden - loud for such small animals.",
                ],
                "de": [
                    "Die Mauersegler füttern ihre Jungen unter den Dächern. Am Abend jagen sie in Gruppen dicht an den Häusern vorbei.",
                    "Die Rosen blühen jetzt am schönsten. Bleib stehen und riech daran.",
                    "Bienen arbeiten an langen Junitagen bis spät abends.",
                    "Auf den Wiesen wird geheut; der Duft zieht über ganze Dörfer.",
                    "Die Kirschen werden reif. Amseln und Stare merken es zuerst.",
                    "Mehlschwalben holen an den Pfützen Lehm und bauen daraus ihre Nester, Kügelchen um Kügelchen.",
                    "Nach dem Eindunkeln hört man im Garten die Igel schnaufen und rascheln - laut für so kleine Tiere.",
                ],
            },
            "early": {
                "en": ["The elder is in flower along the hedges - the time for elderflower cordial."],
                "de": ["An den Hecken blüht der Holunder - Zeit für Holunderblütensirup."],
            },
            "late": {
                "en": ["Fireflies glow along hedges and the edges of woods on warm nights.",
                       "The lime trees are in flower; on warm evenings whole avenues smell of honey."],
                "de": ["In warmen Nächten leuchten an Hecken und Waldrändern die Glühwürmchen.",
                       "Die Linden blühen; an warmen Abenden duften ganze Alleen nach Honig."],
            },
            "warm": {
                "en": ["On warm evenings the field crickets chirp in the meadows until late."],
                "de": ["An warmen Abenden zirpen in den Wiesen die Feldgrillen bis spät."],
            },
            "wet": {
                "en": ["A summer shower, then steam rising off the warm streets."],
                "de": ["Ein Sommerschauer, dann dampft es von den warmen Strassen."],
            },
        },
        7: {
            "any": {
                "en": [
                    "Lavender and buddleia draw the butterflies. Look out for the peacock butterfly.",
                    "On many July evenings you can sit outside until ten.",
                    "In the evening the great green bush-cricket sings from shrubs and treetops - a long, steady whirring.",
                    "Wild strawberries are ripe in the forest clearings. They are tiny and taste stronger than the big ones.",
                    "Redcurrants, raspberries, apricots: in the gardens a lot is ripe at the same time.",
                    "Dragonflies and damselflies patrol every pond and stream.",
                    "At dusk the bats come out and hunt around the street lamps and along the rows of trees.",
                    "Chicory flowers light blue along the roadsides. In the afternoon it closes its blossoms again.",
                    "Young swallows sit in a row on the wire, waiting to be fed.",
                ],
                "de": [
                    "Lavendel und Sommerflieder ziehen Schmetterlinge an. Achte auf das Tagpfauenauge.",
                    "An vielen Juliabenden kann man bis um zehn draussen sitzen.",
                    "Am Abend singt aus Sträuchern und Baumkronen das Grüne Heupferd - ein langes, gleichmässiges Schwirren.",
                    "Auf den Waldlichtungen sind die Walderdbeeren reif. Sie sind winzig und schmecken stärker als die grossen.",
                    "Johannisbeeren, Himbeeren, Aprikosen: In den Gärten ist vieles gleichzeitig reif.",
                    "Libellen patrouillieren an jedem Teich und Bach.",
                    "In der Dämmerung jagen Fledermäuse um die Strassenlampen und den Baumreihen entlang.",
                    "An den Strassenrändern blüht hellblau die Wegwarte. Am Nachmittag schliesst sie ihre Blüten wieder.",
                    "Junge Schwalben sitzen aufgereiht auf dem Draht und warten darauf, gefüttert zu werden.",
                ],
            },
            "late": {
                "en": ["Soon the swifts leave for Africa, almost from one day to the next."],
                "de": ["Bald ziehen die Mauersegler nach Afrika, fast von einem Tag auf den anderen."],
            },
            "warm": {
                "en": ["The walls store the warmth of the day. In the evening you can feel it as you walk past."],
                "de": ["Die Mauern speichern die Wärme des Tages. Am Abend spürt man sie im Vorbeigehen."],
            },
            "wet": {
                "en": ["After a summer shower the air is clear and smells of wet earth."],
                "de": ["Nach einem Sommerregen ist die Luft klar und riecht nach nasser Erde."],
            },
        },
        8: {
            "any": {
                "en": [
                    "Blackberries are ripening along the paths. The black ones that come off easily are the sweet ones.",
                    "Storks and kites look for mice on the stubble fields. Many storks gather in August for the flight south.",
                    "Apples are ripening in the old orchards.",
                    "The garden spiders have grown large. They sit head down in the middle of their webs.",
                    "Grasshoppers chirp in the meadows as soon as it is warm.",
                    "Swallows are feeding their second brood, flying low over the meadows.",
                    "Fully grown sunflowers no longer turn with the sun. A whole field of them faces east.",
                    "Goldfinches sit on the faded thistles and pull out the seeds. The down floats away.",
                    "A hummingbird hawk-moth sometimes hovers in front of the balcony flowers. It looks like a tiny hummingbird, but it is a moth.",
                ],
                "de": [
                    "Entlang der Wege reifen die Brombeeren. Süss sind die schwarzen, die sich leicht lösen.",
                    "Auf den Stoppelfeldern suchen Störche und Milane nach Mäusen. Viele Störche sammeln sich im August für den Flug nach Süden.",
                    "In den alten Obstgärten reifen die Äpfel.",
                    "Die Kreuzspinnen sind gross geworden. Sie sitzen kopfüber mitten in ihrem Netz.",
                    "In den Wiesen zirpen die Heuschrecken, sobald es warm ist.",
                    "Die Schwalben füttern ihre zweite Brut und fliegen tief über die Wiesen.",
                    "Ausgewachsene Sonnenblumen drehen sich nicht mehr mit der Sonne. Ein ganzes Feld schaut nach Osten.",
                    "Distelfinken sitzen auf den verblühten Disteln und zupfen die Samen heraus. Der Flaum fliegt davon.",
                    "Vor den Balkonblumen schwirrt manchmal ein Taubenschwänzchen. Es sieht aus wie ein winziger Kolibri, ist aber ein Falter.",
                ],
            },
            "warm": {
                "en": ["Warm lake water: August is the best month for a swim."],
                "de": ["Warmes Seewasser: Der August ist der beste Monat zum Schwimmen."],
            },
            "wet": {
                "en": ["After a warm rain, mushrooms appear almost overnight at the edges of the woods."],
                "de": ["Nach einem warmen Regen schiessen am Waldrand fast über Nacht Pilze hervor."],
            },
        },
        9: {
            "any": {
                "en": [
                    "The first leaves are turning yellow - limes and birches begin.",
                    "Apples, pears and plums are ready. Harvest time.",
                    "Swallows gather on the wires before they leave. Watch for the flocks.",
                    "Mushrooms appear after rain. Check the forest edges.",
                    "The first grapes are being picked on the sunny slopes.",
                    "In the morning dew hangs in the spider webs, and you see how many there are in every hedge.",
                    "The ivy flowers in September - one of the last big sources of nectar for bees and hoverflies.",
                    "Robins are singing again: a quieter autumn version of their spring song.",
                    "Jays carry off acorns and bury them one by one - thousands in a single autumn.",
                    "Red admiral butterflies sit on the fallen plums and drink the juice.",
                    "Autumn crocuses flower on the damp meadows, pale purple and without a single leaf.",
                ],
                "de": [
                    "Die ersten Blätter werden gelb - Linden und Birken fangen an.",
                    "Äpfel, Birnen, Zwetschgen sind reif. Erntezeit.",
                    "Die Schwalben sammeln sich auf den Drähten, bevor sie ziehen. Achte auf die Schwärme.",
                    "Nach dem Regen kommen die Pilze. Schau an den Waldrändern.",
                    "An den sonnigen Hängen werden die ersten Trauben gelesen.",
                    "Am Morgen hängt Tau in den Spinnennetzen, und man sieht, wie viele es in jeder Hecke sind.",
                    "Im September blüht der Efeu - für Bienen und Schwebfliegen eine der letzten grossen Nektarquellen des Jahres.",
                    "Die Rotkehlchen singen wieder: eine leisere Herbstversion ihres Frühlingslieds.",
                    "Eichelhäher tragen Eicheln davon und vergraben sie einzeln - Tausende in einem Herbst.",
                    "Auf den heruntergefallenen Zwetschgen sitzen Admirale, schwarz-rote Schmetterlinge, und saugen den Saft.",
                    "Auf feuchten Wiesen blühen die Herbstzeitlosen, blasslila und ohne ein einziges Blatt.",
                ],
            },
            "warm": {
                "en": ["Warm September afternoons: summer is taking its time to leave."],
                "de": ["Warme Septembernachmittage: Der Sommer lässt sich Zeit mit dem Gehen."],
            },
        },
        10: {
            "any": {
                "en": [
                    "First the cherry trees turn red, then the beeches copper, and the oaks go brown last.",
                    "Squirrels are busy burying nuts for the winter.",
                    "On clear days you may hear migrating cranes or geese overhead.",
                    "Chestnuts are falling: conkers in the parks, the edible ones in some of the woods.",
                    "Wherever there are vines, the leaves turn yellow and red after the harvest.",
                    "The walnuts are falling. While they are fresh, the bitter skin still peels off.",
                    "In some parks it smells of caramel now: the fallen leaves of the katsura tree do that.",
                    "Fly agarics stand under birches and spruces, red with white spots.",
                    "The tawny owls are calling again at night. In autumn they settle who gets which territory.",
                ],
                "de": [
                    "Zuerst werden die Kirschbäume rot, dann die Buchen kupferfarben, und zuletzt die Eichen braun.",
                    "Eichhörnchen vergraben emsig Nüsse für den Winter.",
                    "An klaren Tagen hört man vielleicht ziehende Kraniche oder Gänse über sich.",
                    "Die Kastanien fallen: in den Parks die Rosskastanien, in manchen Wäldern die essbaren.",
                    "Wo Reben stehen, färbt sich das Laub nach der Lese gelb und rot.",
                    "Die Baumnüsse fallen. Solange sie frisch sind, lässt sich die bittere Haut noch abziehen.",
                    "In manchen Parks riecht es jetzt nach Caramel: Das kommt vom fallenden Laub des Kuchenbaums.",
                    "Unter Birken und Fichten stehen Fliegenpilze, rot mit weissen Tupfen.",
                    "Nachts rufen wieder die Waldkäuze. Im Herbst machen sie ihre Reviere unter sich aus.",
                ],
            },
            "sunny": {
                "en": ["Low October sun through yellow leaves - the woods glow from inside."],
                "de": ["Tiefe Oktobersonne durch gelbes Laub - der Wald leuchtet von innen."],
            },
            "frost": {
                "en": ["After a frosty night every spider web in the grass shows up white in the morning."],
                "de": ["Nach einer Frostnacht sieht man am Morgen jedes Spinnennetz im Gras, ganz in Weiss."],
            },
            "warm": {
                "en": ["A warm October day - the butterflies on the last flowers are making the most of it too."],
                "de": ["Ein warmer Oktobertag - die Schmetterlinge auf den letzten Blüten nutzen ihn auch."],
            },
            "wet": {
                "en": ["Wet woods smell of mushrooms and leaves. Autumn's own perfume."],
                "de": ["Nasse Wälder riechen nach Pilzen und Laub. Das Parfum des Herbstes."],
            },
            "grey": {
                "en": ["On grey days the autumn colours glow even brighter - no harsh light to wash them out."],
                "de": ["An grauen Tagen leuchten die Herbstfarben noch stärker - kein hartes Licht wäscht sie aus."],
            },
        },
        11: {
            "any": {
                "en": [
                    "Rosehips and spindle berries hang bright in the bare hedges.",
                    "Starlings gather in large flocks before dusk and wheel over the fields.",
                    "Hazel catkins are already on the bushes, closed and waiting for February.",
                    "Next year's buds already sit on the beeches and chestnuts. The trees were ready before the leaves fell.",
                    "In November the hedgehogs move into their nests of leaves. A pile of leaves in the garden is all they need.",
                    "Fieldfares and redwings arrive from the north - winter visitors.",
                    "The more leaves fall, the more you can see: old nests, hills, distant rooftops.",
                    "Ducks from the north arrive on the lakes - tufted ducks, pochards, goldeneyes.",
                    "In the evening small grey-brown moths flutter at the window: winter moths, which only fly this late in the year.",
                    "On some lawns leaves stand upright in the ground. Earthworms pulled them into their burrows overnight.",
                    "Rooks have come from the east for the winter. In the evening they fly in long lines to the trees where they sleep.",
                    "A ginkgo often drops all its yellow leaves within a day or two. They lie in a circle around the trunk.",
                ],
                "de": [
                    "Hagebutten und Pfaffenhütchen leuchten in den kahlen Hecken.",
                    "Stare sammeln sich vor der Dämmerung in grossen Schwärmen und kreisen über den Feldern.",
                    "Die Haselkätzchen hängen schon an den Sträuchern, geschlossen, und warten auf den Februar.",
                    "Die Knospen fürs nächste Jahr sitzen schon an Buchen und Kastanien. Die Bäume waren bereit, bevor das Laub fiel.",
                    "Im November ziehen sich die Igel in ihre Laubnester zurück. Ein Laubhaufen im Garten genügt ihnen für den Winter.",
                    "Wacholderdrosseln und Rotdrosseln kommen aus dem Norden - Wintergäste.",
                    "Je mehr Laub fällt, desto mehr sieht man: alte Nester, Hügel, ferne Dächer.",
                    "Auf den Seen kommen die Wintergäste aus dem Norden an - Reiher-, Tafel- und Schellenten.",
                    "Am Abend flattern kleine graubraune Falter ans Fenster: Frostspanner, die erst so spät im Jahr fliegen.",
                    "Auf manchem Rasen stecken Blätter senkrecht im Boden. Regenwürmer haben sie in der Nacht in ihre Gänge gezogen.",
                    "Für den Winter sind Saatkrähen aus dem Osten da. Am Abend fliegen sie in langen Reihen zu ihren Schlafbäumen.",
                    "Ein Ginkgo verliert sein gelbes Laub oft innert ein, zwei Tagen. Es liegt dann im Kreis um den Stamm.",
                ],
            },
            "grey": {
                "en": ["In the November grey, the last yellow birches and larches shine like lamps."],
                "de": ["Im Novembergrau leuchten die letzten gelben Birken und Lärchen wie Lampen."],
            },
            "frost": {
                "en": ["After a frosty night some trees drop almost all their leaves at once, as soon as the sun reaches them."],
                "de": ["Nach einer Frostnacht lassen manche Bäume fast alle Blätter auf einmal fallen, sobald die Sonne sie erreicht."],
            },
            "sunny": {
                "en": ["A sunny November day is worth more than three in May. The bare branches let the sun through to the ground."],
                "de": ["Ein sonniger Novembertag ist mehr wert als drei im Mai. Die kahlen Äste lassen die Sonne bis auf den Boden."],
            },
            "wet": {
                "en": ["Rain on the fallen leaves: the woods smell rich and earthy.",
                       "Robins sing even in the rain.",
                       "After rain, the fungi season carries on at the forest edges."],
                "de": ["Regen auf dem Laub: Der Wald riecht satt und erdig.",
                       "Rotkehlchen singen sogar im Regen.",
                       "Nach dem Regen geht die Pilzsaison an den Waldrändern weiter."],
            },
        },
        12: {
            "any": {
                "en": [
                    "Robins sing all winter, the females too. Each one defends its own patch.",
                    "Now you can see the mistletoe: round green balls high in the bare treetops.",
                    "Winter ducks from the north gather on the lakes and rivers.",
                    "Holly berries and rose hips see the blackbirds and thrushes through the cold.",
                    "Under the fallen leaves the snowdrops already have roots and their first tips. They are waiting for milder days.",
                    "The bare trees show their shapes now - every species has its own silhouette.",
                    "Hazel catkins hang ready on the bare bushes. In a mild winter the first open in January.",
                    "Tits, nuthatches and finches travel together in mixed flocks now. A feeder brings them close.",
                    "Tawny owls call on December nights. They are pairing up for the year ahead.",
                    "The buds on the trees are next spring already, packed small and sealed against the cold.",
                    "Long-tailed tits move through the hedges in small, chattering groups - tiny round birds with tails longer than their bodies.",
                    "Siskins and goldfinches hang upside down in the alders and birches, picking out the tiny seeds.",
                    "Grey herons stand motionless out in the meadows - in winter they hunt mice as much as fish.",
                    "Winter wheat stands green in the fields - sown in autumn, it sits out the cold as young grass.",
                    "Squirrels stay active all winter. A spruce cone gnawed down to its core shows where one has eaten.",
                    "Turkey tail fungi sit in banded fans on dead wood - easy to find now that the undergrowth is bare.",
                    "On mild days winter gnats dance in small swarms in the shelter of the hedges. A few degrees above freezing is enough for them.",
                    "Young beeches and beech hedges keep their leaves all winter, copper brown and rustling.",
                ],
                "de": [
                    "Rotkehlchen singen den ganzen Winter, auch die Weibchen. Jedes verteidigt sein eigenes Revier.",
                    "Jetzt sieht man die Misteln: runde grüne Kugeln hoch oben in den kahlen Bäumen.",
                    "Winterenten aus dem Norden sammeln sich auf Seen und Flüssen.",
                    "Stechpalmenbeeren und Hagebutten bringen Amseln und Drosseln durch die Kälte.",
                    "Unter dem Laub haben die Schneeglöckchen schon Wurzeln und erste Spitzen. Sie warten auf mildere Tage.",
                    "Die kahlen Bäume zeigen jetzt ihre Formen - jede Art hat ihre eigene Silhouette.",
                    "Die Haselkätzchen hängen bereit an den kahlen Sträuchern. In einem milden Winter öffnen sich die ersten im Januar.",
                    "Meisen, Kleiber und Finken ziehen jetzt in gemischten Trupps umher. Ein Futterhaus holt sie nah heran.",
                    "Waldkäuze rufen in den Dezembernächten. Sie finden sich jetzt zu Paaren fürs nächste Jahr.",
                    "Die Knospen an den Bäumen sind schon der nächste Frühling, klein verpackt und gegen die Kälte versiegelt.",
                    "Schwanzmeisen ziehen in kleinen, wispernden Trupps durch die Hecken - winzige runde Vögel mit Schwänzen, länger als ihr Körper.",
                    "Erlenzeisige und Distelfinken hängen kopfüber in Erlen und Birken und picken die winzigen Samen heraus.",
                    "Graureiher stehen reglos mitten auf den Wiesen - im Winter jagen sie ebenso Mäuse wie Fische.",
                    "Die Wintersaat steht grün auf den Feldern - im Herbst gesät, übersteht sie die Kälte als junges Gras.",
                    "Eichhörnchen sind den ganzen Winter unterwegs. Ein bis auf die Spindel abgenagter Tannzapfen zeigt, wo eines gefressen hat.",
                    "Auf totem Holz sind jetzt die Schmetterlingstrameten gut zu sehen - Pilze, die wie kleine gebänderte Fächer aussehen.",
                    "An milden Tagen tanzen Wintermücken in kleinen Schwärmen im Schutz der Hecken. Ihnen genügen wenige Grad über null.",
                    "Junge Buchen und Buchenhecken behalten ihr Laub den ganzen Winter, kupferbraun und raschelnd.",
                ],
            },
            "sunny": {
                "en": ["The low sun shines in under the branches now, far into the woods."],
                "de": ["Die tiefe Sonne scheint jetzt unter den Ästen hindurch, bis weit in den Wald hinein."],
            },
            "frost": {
                "en": ["Hoarfrost on the hedges: a whole landscape drawn in white.",
                       "Frost edges every fallen leaf with fine ice needles - each one outlined in white."],
                "de": ["Raureif an den Hecken: eine ganze Landschaft in Weiss gezeichnet.",
                       "Der Frost säumt jedes Blatt am Boden mit feinen Eisnadeln - jedes einzelne weiss umrandet."],
            },
            "snow": {
                "en": ["Snow on the evergreens - the robins look twice as red against it.",
                       "Snow lies in a thin line along every branch, and the bare trees turn into drawings."],
                "de": ["Schnee auf den Nadelbäumen - die Rotkehlchen wirken davor doppelt so rot.",
                       "Der Schnee liegt als dünner Strich auf jedem Ast, und die kahlen Bäume werden zu Zeichnungen."],
            },
            "grey": {
                "en": ["On a grey day the colours of bark, moss and the last leaves look deeper - no glare to wash them out."],
                "de": ["An einem grauen Tag wirken die Farben von Rinde, Moos und letztem Laub tiefer - kein grelles Licht bleicht sie aus."],
            },
            "wet": {
                "en": ["After rain the moss on trunks and stones swells up and turns a rich green.",
                       "When it rains, the water runs down the smooth beech trunks in dark stripes."],
                "de": ["Nach dem Regen quillt das Moos auf Stämmen und Steinen auf und wird sattgrün.",
                       "Bei Regen läuft das Wasser in dunklen Streifen an den glatten Buchenstämmen hinunter."],
            },
            "cold": {
                "en": ["In the cold the small birds fluff up their feathers until they are almost round.",
                       "In the cold, ducks and gulls stand on one leg. They warm the other one in their feathers."],
                "de": ["In der Kälte plustern die kleinen Vögel ihr Gefieder auf, bis sie fast kugelrund sind.",
                       "In der Kälte stehen Enten und Möwen auf einem Bein. Das andere wärmen sie im Gefieder."],
            },
        },
    },

    "alpine": {
        1: {
            "any": {
                "en": [
                    "Where snow lies, it throws the light back. On clear days even the shade is bright.",
                    "Chamois and ibex come lower in deep winter; look along the sunny slopes.",
                    "On mild days snow fleas - tiny springtails - dot the snow near the trees.",
                    "Ravens and alpine choughs work the ski areas for scraps.",
                    "Bearded vultures are already sitting on eggs - they breed in the middle of winter.",
                    "Ptarmigan dig into the powder snow to sleep. It is warmer in there than outside.",
                    "Crossbills breed even now, as long as the spruces carry cones.",
                    "Under the snow the voles dig tunnels. When it melts in spring, the whole network shows.",
                ],
                "de": [
                    "Wo Schnee liegt, wirft er das Licht zurück. An klaren Tagen ist dann sogar der Schatten hell.",
                    "Gämsen und Steinböcke kommen im tiefen Winter weiter herunter; schau an den Sonnenhängen.",
                    "An milden Tagen sprenkeln Schneeflöhe - winzige Springschwänze - den Schnee bei den Bäumen.",
                    "Kolkraben und Alpendohlen suchen die Skigebiete nach Resten ab.",
                    "Die Bartgeier sitzen schon auf ihren Eiern - sie brüten mitten im Winter.",
                    "Schneehühner graben sich zum Schlafen in den Pulverschnee. Darin ist es wärmer als draussen.",
                    "Fichtenkreuzschnäbel brüten sogar jetzt, solange die Fichten Zapfen tragen.",
                    "Unter dem Schnee graben die Wühlmäuse Gänge. Wenn er im Frühling schmilzt, sieht man das ganze Netz.",
                ],
            },
            "sunny": {
                "en": ["On sunny days the south-facing slopes are already warm enough to sit out at lunchtime."],
                "de": ["An sonnigen Tagen sind die Südhänge mittags schon warm genug zum Draussensitzen."],
            },
            "snow": {
                "en": ["Fresh snow shows who passed in the night: mountain hare, fox, black grouse."],
                "de": ["Frischer Schnee zeigt, wer in der Nacht vorbeikam: Schneehase, Fuchs, Birkhuhn."],
            },
            "frost": {
                "en": ["Sparkling frost on the snow crust - the clearest air of the year."],
                "de": ["Glitzernder Reif auf dem Harsch - die klarste Luft des Jahres."],
            },
        },
        2: {
            "any": {
                "en": [
                    "On south-facing slopes the snow is starting to pull back around the rocks.",
                    "Down in the valleys hazel and alder are already flowering, while it is still winter up here.",
                    "Great tits and nuthatches start calling again on bright mornings.",
                    "The sun clears the ridges a little earlier every week.",
                    "The sun is reaching valley villages again that lay in shadow for weeks.",
                    "Golden eagles are displaying over their territories - long dives and climbs on clear days.",
                    "Icicles grow on the south side of the roofs: thawing by day, freezing by night.",
                    "Black woodpeckers are drumming in the mountain forest - long, deep rolls that carry a long way.",
                ],
                "de": [
                    "An Südhängen zieht sich der Schnee rund um die Felsen langsam zurück.",
                    "Unten in den Tälern blühen schon Hasel und Erle, während hier oben noch Winter ist.",
                    "Kohlmeisen und Kleiber rufen an hellen Morgen wieder.",
                    "Die Sonne kommt jede Woche ein wenig früher über die Grate.",
                    "Die Sonne erreicht wieder Taldörfer, die wochenlang im Schatten lagen.",
                    "Steinadler zeigen ihre Balzflüge über dem Revier - lange Sturzflüge und Aufstiege an klaren Tagen.",
                    "An der Südseite der Dächer wachsen Eiszapfen: tagsüber taut es, nachts friert es.",
                    "Im Bergwald trommeln die Schwarzspechte - lange, tiefe Wirbel, die weit zu hören sind.",
                ],
            },
            "sunny": {
                "en": ["Sunny days soften the snow by noon - a first taste of the spring snow to come."],
                "de": ["Sonnige Tage machen den Schnee bis Mittag weich - ein erster Vorgeschmack auf den Sulzschnee."],
            },
            "snow": {
                "en": ["Another layer of snow: the mountains are filling up their reserves for the spring rivers."],
                "de": ["Noch eine Schicht Schnee: Die Berge füllen ihre Vorräte für die Frühlingsflüsse auf."],
            },
        },
        3: {
            "any": {
                "en": [
                    "The snow is sinking and getting heavier. Below about a thousand metres it now goes quickly.",
                    "The first crocuses push up at the edge of the melting snow.",
                    "Meltwater is starting to run - the streams get louder week by week.",
                    "Marmots are still asleep, but not for long - the first come out through the snow in April.",
                    "Alpine choughs follow the skiers up; down in the valley the first coltsfoot is out.",
                    "Larch buds are swelling; in a few weeks the bare trees turn the lightest green on the mountain.",
                    "Winter heath flowers pink on the sunny slopes, often right beside the last snow.",
                ],
                "de": [
                    "Der Schnee sackt zusammen und wird schwer. Unterhalb von etwa tausend Metern geht er jetzt schnell weg.",
                    "Am Rand des schmelzenden Schnees stossen die ersten Krokusse durch.",
                    "Das Schmelzwasser beginnt zu fliessen - die Bäche werden Woche für Woche lauter.",
                    "Die Murmeltiere schlafen noch, aber nicht mehr lange - die ersten kommen im April durch den Schnee.",
                    "Die Alpendohlen folgen den Skifahrern nach oben; unten im Tal blüht der erste Huflattich.",
                    "Die Lärchenknospen schwellen; in wenigen Wochen tragen die kahlen Bäume das hellste Grün am Berg.",
                    "An den Sonnenhängen blüht rosa die Schneeheide, oft gleich neben dem letzten Schnee.",
                ],
            },
            "late": {
                "en": ["The black grouse are displaying at dawn, in clearings near the treeline."],
                "de": ["Die Birkhähne balzen, in der Morgendämmerung auf Lichtungen nahe der Waldgrenze."],
            },
            "sunny": {
                "en": ["Spring snow: frozen in the morning, soft by noon. The best time of the ski year."],
                "de": ["Sulzschnee: am Morgen gefroren, am Mittag weich. Die schönste Zeit des Skijahres."],
            },
            "snow": {
                "en": ["Fresh snow in March: on the sunny slopes it is often gone again within a day or two."],
                "de": ["Frischer Schnee im März: An den Sonnenhängen ist er oft nach ein, zwei Tagen wieder weg."],
            },
        },
        4: {
            "any": {
                "en": [
                    "Marmots are coming out of hibernation on the alpine pastures.",
                    "The valley orchards are in blossom below, while the slopes above are still white.",
                    "Soldanella pushes its fringed bells right through the last snow.",
                    "The snow is retreating up the slopes, a little higher every week.",
                    "Ptarmigan and mountain hares are turning brown again as the snow retreats.",
                    "Common frogs spawn in mountain lakes that still have ice floating on them.",
                ],
                "de": [
                    "Auf den Alpweiden kommen die Murmeltiere aus dem Winterschlaf.",
                    "Unten im Tal blühen die Obstgärten, während die Hänge darüber noch weiss sind.",
                    "Das Alpenglöckchen schiebt seine gefransten Glocken direkt durch den letzten Schnee.",
                    "Der Schnee zieht sich die Hänge hinauf zurück, jede Woche ein Stück höher.",
                    "Schneehühner und Schneehasen werden wieder braun, während der Schnee zurückweicht.",
                    "Grasfrösche laichen in Bergseen, auf denen noch Eis schwimmt.",
                ],
            },
            "sunny": {
                "en": ["On sunny days the meltwater roars - winter is running down into the valley."],
                "de": ["An sonnigen Tagen rauscht das Schmelzwasser - der Winter fliesst ins Tal."],
            },
            "wet": {
                "en": ["Rain up here washes the last snow off the meadows; the green follows within days."],
                "de": ["Regen hier oben wäscht den letzten Schnee von den Wiesen; das Grün folgt innert Tagen."],
            },
        },
        5: {
            "any": {
                "en": [
                    "Gentians and crocuses colour the pastures as the snow line climbs.",
                    "The larches turn a soft new green - the brightest green in the mountains.",
                    "The cuckoo and the first redstarts are back in the mountain villages.",
                    "The waterfalls are at their fullest with the snowmelt.",
                    "Pasqueflowers open their furry purple bells on the sunny slopes.",
                ],
                "de": [
                    "Enziane und Krokusse färben die Weiden, während die Schneegrenze steigt.",
                    "Die Lärchen werden zart neugrün - das hellste Grün in den Bergen.",
                    "Kuckuck und die ersten Rotschwänze sind zurück in den Bergdörfern.",
                    "Die Wasserfälle führen mit der Schneeschmelze am meisten Wasser.",
                    "Die Kuhschellen öffnen ihre pelzigen, violetten Glocken an den Sonnenhängen.",
                ],
            },
            "late": {
                "en": ["The first chamois kids are born. Within hours they follow their mothers over the rocks."],
                "de": ["Die ersten Gämskitze kommen zur Welt. Nach wenigen Stunden folgen sie der Mutter durch die Felsen."],
            },
            "sunny": {
                "en": ["Warm sun on the high meadows - the marmots are out sunbathing too."],
                "de": ["Warme Sonne auf den hohen Wiesen - auch die Murmeltiere liegen an der Sonne."],
            },
        },
        6: {
            "any": {
                "en": [
                    "The alpine meadows are in full flower: gentian, globeflower, and soon the alpine roses.",
                    "The cows are going up to the alps - the season of cowbells begins.",
                    "On clear evenings the peaks glow pink when the valley is already in shadow.",
                    "Snowfields linger in the gullies, bright against the new green.",
                    "Young marmots show themselves at the burrow entrances for the first time.",
                ],
                "de": [
                    "Die Alpwiesen stehen in voller Blüte: Enzian, Trollblume, bald die Alpenrosen.",
                    "Die Kühe ziehen auf die Alp - die Zeit der Kuhglocken beginnt.",
                    "An klaren Abenden glühen die Gipfel rosa, wenn das Tal schon im Schatten liegt.",
                    "In den Rinnen halten sich Schneefelder, hell vor dem neuen Grün.",
                    "Junge Murmeltiere zeigen sich zum ersten Mal am Eingang ihres Baus.",
                ],
            },
            "warm": {
                "en": ["Warm, and the air still stays fresh: this is what people come up here for in summer."],
                "de": ["Warm, und die Luft bleibt trotzdem frisch: Dafür kommt man im Sommer hier herauf."],
            },
            "wet": {
                "en": ["After the rain the meadows smell of herbs, and the clouds hang in the valleys below.",
                       "After rain the alpine salamanders come out onto the paths, shiny and black all over."],
                "de": ["Nach dem Regen duften die Wiesen nach Kräutern, und die Wolken hängen unten in den Tälern.",
                       "Nach dem Regen kommen die Alpensalamander auf die Wege, glänzend und ganz schwarz."],
            },
        },
        7: {
            "any": {
                "en": [
                    "The alpine roses colour the slopes red.",
                    "Edelweiss and alpine asters are flowering on the rocky ground higher up.",
                    "Cowbells, hay and wild thyme - the sound and smell of an alpine summer.",
                    "Bilberries are ripening on the slopes.",
                    "Glacier streams run milky and loud in the afternoon warmth.",
                    "The black vanilla orchid flowers in the mountain meadows, small and dark red. It smells of chocolate.",
                ],
                "de": [
                    "Die Alpenrosen färben die Hänge rot.",
                    "Weiter oben blühen auf steinigem Boden Edelweiss und Alpenastern.",
                    "Kuhglocken, Heu und wilder Thymian - der Klang und Duft eines Alpsommers.",
                    "An den Hängen reifen die Heidelbeeren.",
                    "Die Gletscherbäche fliessen am Nachmittag milchig und laut.",
                    "Auf den Bergwiesen blüht das Männertreu, eine kleine dunkelrote Orchidee. Sie duftet nach Schokolade.",
                ],
            },
            "sunny": {
                "en": ["Clear mornings up here start cool and blue - the best hours for a hike."],
                "de": ["Klare Morgen hier oben beginnen kühl und blau - die besten Stunden für eine Wanderung."],
            },
            "wet": {
                "en": ["A summer storm in the mountains passes quickly; the air afterwards is like glass."],
                "de": ["Ein Sommergewitter in den Bergen zieht schnell vorbei; die Luft danach ist wie Glas."],
            },
        },
        8: {
            "any": {
                "en": [
                    "Bilberries and wild raspberries are ripe along the trails.",
                    "The hay is in; the meadows are cut short and smell sweet.",
                    "Marmots are fattening up for winter, whistling from the rocks.",
                    "Late-summer light on the peaks is warm and golden in the evening.",
                    "The stone pine cones are ripening, and the nutcrackers are already harvesting.",
                    "The silver thistle closes before rain. As long as it is wide open, the weather usually stays dry.",
                ],
                "de": [
                    "Entlang der Wege sind Heidelbeeren und Waldhimbeeren reif.",
                    "Das Heu ist eingebracht; die Wiesen sind kurz geschnitten und duften süss.",
                    "Die Murmeltiere fressen sich Winterspeck an und pfeifen von den Felsen.",
                    "Das Spätsommerlicht auf den Gipfeln ist am Abend warm und golden.",
                    "Die Arvenzapfen reifen, und die Tannenhäher ernten schon.",
                    "Die Silberdistel schliesst sich, bevor es regnet. Solange sie weit offen ist, bleibt es meist trocken.",
                ],
            },
            "sunny": {
                "en": ["Long clear days for the high trails - the snow is gone from all but the highest paths."],
                "de": ["Lange klare Tage für die hohen Wege - Schnee liegt nur noch auf den höchsten Pfaden."],
            },
        },
        9: {
            "any": {
                "en": [
                    "The cows come down from the alps, decorated with flowers - the season of the Alpabzug.",
                    "Bilberry leaves turn red, colouring whole slopes.",
                    "Autumn crocuses dot the pastures after the cows have gone.",
                    "Rowan berries glow red along the paths.",
                    "Marmots carry dry grass into their burrows by the mouthful. It becomes their bed for the winter.",
                ],
                "de": [
                    "Die Kühe kommen geschmückt von der Alp herunter - die Zeit der Alpabzüge.",
                    "Das Heidelbeerlaub wird rot und färbt ganze Hänge.",
                    "Nach dem Alpabzug sprenkeln Herbstzeitlosen die Weiden.",
                    "Die Vogelbeeren leuchten rot entlang der Wege.",
                    "Die Murmeltiere tragen trockenes Gras in ihren Bau, ein Maul voll nach dem anderen. Es wird ihr Bett für den Winter.",
                ],
            },
            "late": {
                "en": ["The stags are roaring in the forests. Still evenings are the best time to hear them."],
                "de": ["In den Wäldern röhren jetzt die Hirsche. Am besten hört man sie an stillen Abenden."],
            },
            "frost": {
                "en": ["After a frosty night the air is clear. In the September sun it still gets warm."],
                "de": ["Nach einer Frostnacht ist die Luft klar. An der Septembersonne wird es trotzdem noch warm."],
            },
        },
        10: {
            "any": {
                "en": [
                    "The larches are turning gold - the mountains' last and best colour.",
                    "Clear autumn days give the longest views of the year.",
                    "Above the valley fog, the mountains are often in full sun.",
                    "The chamois are growing their dark winter coats.",
                    "In October the marmots go underground and plug the entrance from the inside.",
                    "A nutcracker hides tens of thousands of stone pine seeds in one autumn. It finds most of them again, even under snow.",
                ],
                "de": [
                    "Die Lärchen werden golden - die letzte und schönste Farbe der Berge.",
                    "Klare Herbsttage bringen die beste Fernsicht des Jahres.",
                    "Über dem Nebel im Tal liegen die Berge oft in voller Sonne.",
                    "Die Gämsen bekommen ihr dunkles Winterfell.",
                    "Im Oktober ziehen sich die Murmeltiere unter die Erde zurück und verschliessen den Eingang von innen.",
                    "Ein Tannenhäher versteckt in einem Herbst Zehntausende Arvennüsse. Die meisten findet er wieder, sogar unter dem Schnee.",
                ],
            },
            "snow": {
                "en": ["The first snow dusts the peaks - autumn colours below, winter white above."],
                "de": ["Der erste Schnee pudert die Gipfel - unten Herbstfarben, oben Winterweiss."],
            },
            "sunny": {
                "en": ["Warm sun on the larches: the slopes look lit from inside."],
                "de": ["Warme Sonne auf den Lärchen: Die Hänge sehen aus wie von innen beleuchtet."],
            },
        },
        11: {
            "any": {
                "en": [
                    "The November fog often stays down in the valleys; up here the sun is easier to find.",
                    "The larches drop their needles, carpeting the paths in gold.",
                    "The mountain villages are quiet between the seasons. Many lifts and hotels are taking a break.",
                    "Ptarmigan and mountain hares are turning white for the winter.",
                    "Chamois are in their rut now; the bucks chase each other across the steep slopes.",
                    "The first snow on the peaks sharpens every ridge line.",
                    "Nutcrackers are living off the stone pine seeds they hid in autumn.",
                ],
                "de": [
                    "Der Novembernebel bleibt oft unten in den Tälern; hier oben ist die Sonne leichter zu finden.",
                    "Die Lärchen werfen ihre Nadeln ab und legen einen goldenen Teppich auf die Wege.",
                    "In den Bergdörfern ist es still zwischen den Saisons. Viele Bahnen und Hotels machen Pause.",
                    "Schneehühner und Schneehasen werden weiss für den Winter.",
                    "Die Gämsen sind in der Brunft; die Böcke jagen einander über die steilen Hänge.",
                    "Der erste Schnee auf den Gipfeln zeichnet jede Gratlinie scharf.",
                    "Die Tannenhäher leben von den Arvennüssen, die sie im Herbst versteckt haben.",
                ],
            },
            "snow": {
                "en": ["New snow, and with it comes the quiet. Stop outside for a moment and listen."],
                "de": ["Neuer Schnee, und mit ihm kommt die Stille. Bleib draussen einen Moment stehen und hör hin."],
            },
            "sunny": {
                "en": ["Sunny November days up here can be warmer than in the fog below."],
                "de": ["Sonnige Novembertage können hier oben wärmer sein als unten im Nebel."],
            },
        },
        12: {
            "any": {
                "en": [
                    "Winter is settling in up here: clear nights, short days, and often there is already snow.",
                    "Golden eagles are easier to spot over the snowy slopes now.",
                    "Ibex gather on the sunny cliffs, where the snow slides off first.",
                    "Where snow lies, the nights are bright too. You can often find the way without a lamp.",
                    "Ibex are in their rut - December is when the big males join the herds.",
                    "Above the valley fog the days are often clear, and the view reaches further than at other times of year.",
                    "Marmots are deep asleep under the snow, a whole family in one burrow.",
                    "The dipper sings by the stream even in winter, and dives for food in the ice-cold water.",
                ],
                "de": [
                    "Der Winter richtet sich hier oben ein: klare Nächte, kurze Tage, und oft liegt schon Schnee.",
                    "Steinadler sind über den verschneiten Hängen jetzt leichter zu entdecken.",
                    "Steinböcke sammeln sich an den sonnigen Felsen, wo der Schnee zuerst abrutscht.",
                    "Wo Schnee liegt, sind auch die Nächte hell. Oft findet man den Weg ohne Lampe.",
                    "Die Steinböcke sind in der Brunft - im Dezember stossen die grossen Böcke zu den Herden.",
                    "Über dem Talnebel sind die Tage oft klar, und die Sicht reicht weiter als sonst im Jahr.",
                    "Die Murmeltiere schlafen tief unter dem Schnee, die ganze Familie in einem Bau.",
                    "Die Wasseramsel singt auch im Winter am Bach und taucht im eiskalten Wasser nach Futter.",
                ],
            },
            "snow": {
                "en": ["Fresh snow: in the mountain woods it is so quiet that you can hear it slide off the branches."],
                "de": ["Neuschnee: In den Bergwäldern ist es so still, dass man ihn von den Ästen rutschen hört."],
            },
            "sunny": {
                "en": ["Few things dazzle like sun on fresh snow. Sunglasses, even in December."],
                "de": ["Kaum etwas blendet so wie Sonne auf frischem Schnee. Sonnenbrille, sogar im Dezember."],
            },
        },
    },
}


# For grey days in the cold months: it is still far brighter outside than in.
# An overcast sky gives a few thousand lux at midday, a lit room a few
# hundred - so "many times" holds; no figure is claimed.
GREY_LIGHT = {
    "en": [
        "Even on a grey day it is many times brighter outside at midday than in any room.",
        "A grey sky does not dazzle and casts no shadows, and still it gives far more light than the lamps indoors.",
        "Indoors it seems bright enough because the eye adjusts. One step outside the door shows the difference.",
        "Around midday the light is at its strongest, even when the sun stays out of sight.",
        "Daylight sets the body clock, even through clouds. The light in the morning helps most.",
        "Photographers like grey days: the light is soft, and nobody has to squint.",
        "Clouds spread the light evenly. On a grey day the north side of a house is about as bright as the south side.",
    ],
    "de": [
        "Auch an einem grauen Tag ist es draussen am Mittag um ein Vielfaches heller als in jedem Zimmer.",
        "Ein grauer Himmel blendet nicht und wirft keine Schatten, und doch gibt er viel mehr Licht als die Lampen drinnen.",
        "Drinnen wirkt es hell genug, weil sich das Auge anpasst. Ein Schritt vor die Tür zeigt den Unterschied.",
        "Über Mittag ist das Licht am stärksten, auch wenn die Sonne sich nicht zeigt.",
        "Tageslicht stellt die innere Uhr, auch durch die Wolken hindurch. Am meisten hilft das Licht am Vormittag.",
        "Fotografen mögen graue Tage: Das Licht ist weich, und niemand muss die Augen zukneifen.",
        "Wolken verteilen das Licht gleichmässig. An einem grauen Tag ist es auf der Nordseite eines Hauses etwa so hell wie auf der Südseite.",
    ],
}


# Suggestions for actually using the light when it is there. Kept concrete and
# small enough to act on the same day. The one invitation in a winter message.
SUN_ENJOYMENT = {
    "en": [
        "The sun is at its highest around midday. A good time to take your break outside.",
        "Go out while it is bright. Daylight wakes you up, even in a thick coat.",
        "If there is time for only one walk today, take it while the sun is up.",
        "Sit by the window if you cannot get out. It is much brighter there than further back in the room.",
        "Light in the morning helps the body clock most. A short stretch on foot is a good start.",
        "Half an hour in the sun is rarely regretted. Whatever is waiting indoors will still be there afterwards.",
        "If there is a south-facing bench anywhere near you, this is its moment.",
        "Coffee outside instead of at the desk - small trade, noticeable difference.",
        "If it is cold, put on another layer. Sun like this does not come every day.",
        "Even ten minutes outside do you good. It does not need to be a proper walk.",
        "Face the sun for a minute and close your eyes. Winter sun is warmer than it looks.",
        "Take a detour today, the one with the most sun on it.",
        "Walk on the sunny side of the street today. It feels a few degrees warmer, and it costs nothing.",
        "Find a wall with the sun on it and lean against it for a while. Stone holds the warmth.",
        "Step out onto the balcony or in front of the door for a moment. Even that gets you a little sun.",
    ],
    "de": [
        "Über Mittag steht die Sonne am höchsten. Eine gute Zeit, um die Pause nach draussen zu verlegen.",
        "Geh hinaus, solange es hell ist. Tageslicht macht wach, auch im dicken Mantel.",
        "Wenn heute nur Zeit für einen Spaziergang ist, dann am besten, solange die Sonne scheint.",
        "Wenn du nicht hinauskommst, setz dich ans Fenster. Dort ist es viel heller als weiter hinten im Zimmer.",
        "Licht am Vormittag hilft der inneren Uhr am meisten. Ein kurzes Stück zu Fuss ist ein guter Anfang.",
        "Eine halbe Stunde an der Sonne bereut man selten. Was drinnen wartet, wartet auch danach noch.",
        "Falls irgendwo in deiner Nähe eine Bank nach Süden zeigt: Jetzt ist ihr Moment.",
        "Kaffee draussen statt am Schreibtisch - kleiner Tausch, spürbarer Unterschied.",
        "Wenn es kalt ist, zieh eine Schicht mehr an. So viel Sonne gibt es nicht jeden Tag.",
        "Schon zehn Minuten draussen tun gut. Es muss kein richtiger Spaziergang sein.",
        "Halte das Gesicht eine Minute in die Sonne und schliess die Augen. Wintersonne ist wärmer, als sie aussieht.",
        "Mach heute einen Umweg, am besten einen, auf den die Sonne scheint.",
        "Geh heute auf der Sonnenseite der Strasse. Dort fühlt es sich ein paar Grad wärmer an, und es kostet nichts.",
        "Such dir eine Mauer, auf die die Sonne scheint, und lehn dich eine Weile an. Stein speichert die Wärme.",
        "Stell dich kurz auf den Balkon oder vor die Haustür. Schon das bringt dir ein bisschen Sonne.",
    ],
}


# ===== Evenings =====
#
# The fallback lead after dusk in the cold phases, in place of PHASES: the
# day is over, so these are about the evening itself. No figures.

EVENINGS = {
    "darkening": {
        "en": [
            "The day is done, and the evening is long. That is one of the good things about this season.",
            "Dark early means a long evening. Room for a film, a game, a slow dinner.",
            "Lamps on, curtains drawn, something warm in a cup. This season is good at evenings.",
            "This is the time of year when staying in needs no excuse.",
            "A long evening is a good place for the book that has been waiting since summer.",
            "Evenings like this are for cooking something that takes its time. The oven warms the kitchen along the way.",
            "The nights are long enough now to sleep properly. It is the one season that hands out extra rest.",
            "Lit windows up and down the street: for once everyone is home at the same time.",
            "An evening walk at this time of year has the streets almost to itself, and every window is a small stage.",
            "Candles look right again. So do blankets, thick socks and second helpings.",
            "Nothing more is expected of today. The evening is yours.",
            "Long evenings are when people get round to each other: a call, a visit, a table that stays full a while.",
            "The best seat of the season is the one nearest the lamp.",
            "Warm light indoors, cold air on the other side of the glass. The contrast is half the comfort.",
            "The kettle, the radio, a pot on low heat: that is what a cosy evening sounds like.",
        ],
        "de": [
            "Der Tag ist vorbei, und der Abend ist lang. Das ist das Schöne an dieser Jahreszeit.",
            "Früh dunkel heisst langer Abend. Platz für einen Film, ein Spiel, ein langsames Abendessen.",
            "Lampen an, Vorhänge zu, etwas Warmes in der Tasse. Abende kann diese Jahreszeit gut.",
            "Das ist die Jahreszeit, in der Daheimbleiben keine Ausrede braucht.",
            "An einem langen Abend kommt endlich das Buch dran, das seit dem Sommer wartet.",
            "Solche Abende sind für Gerichte, die Zeit brauchen. Der Ofen wärmt nebenbei die Küche.",
            "Die Nächte sind jetzt lang genug, um richtig zu schlafen. Keine andere Jahreszeit schenkt so viel Ruhe.",
            "Erleuchtete Fenster die ganze Strasse entlang: Für einmal sind alle gleichzeitig zu Hause.",
            "Wer jetzt abends spazieren geht, hat die Strassen fast für sich, und jedes Fenster ist eine kleine Bühne.",
            "Kerzen passen wieder. Decken, dicke Socken und ein Nachschlag auch.",
            "Heute musst du nichts mehr. Der Abend gehört dir.",
            "An langen Abenden findet man endlich Zeit füreinander: ein Anruf, ein Besuch, ein Essen, nach dem alle noch sitzen bleiben.",
            "Der beste Platz der Saison ist der gleich neben der Lampe.",
            "Warmes Licht drinnen, kalte Luft auf der anderen Seite der Scheibe. Der Gegensatz ist die halbe Gemütlichkeit.",
            "Wasserkocher, Radio, ein Topf auf kleiner Flamme: So klingt ein gemütlicher Abend.",
        ],
    },
    "returning_light": {
        "en": [
            "Another winter day done. Tomorrow is a little longer.",
            "Tomorrow it gets dark a little later than today. That is how it goes now, every evening until June.",
            "The long winter evenings are still here. Make use of them: in spring you will want to be outside.",
            "Winter evenings are for slow food and early nights. Spring will ask more of you soon enough.",
            "While you sleep tonight, spring comes one day closer.",
            "Lamps on, something warm in a cup. A winter evening does not need much more.",
            "Nothing more is expected of today. Tomorrow is a new day, and a slightly longer one.",
            "A winter evening is a good place for making plans. The days to carry them out are on their way.",
            "Seed catalogues, hiking maps, summer plans: winter evenings are when the bright half of the year gets planned.",
            "The evening is long enough for the book, the film and an early night. Use it while it lasts.",
            "Cold outside, warm inside, and the year heading the right way. A good evening to be home.",
            "Tonight is a little shorter than last night. It has been that way since the solstice, and it adds up.",
            "Soup, a blanket, an early night. Winter still knows how to do evenings.",
            "Rest is part of the season. Spring comes by itself.",
        ],
        "de": [
            "Wieder ein Wintertag geschafft. Der morgige ist ein bisschen länger.",
            "Morgen wird es ein wenig später dunkel als heute. So geht das jetzt jeden Abend, bis in den Juni.",
            "Die langen Winterabende sind noch da. Nutz sie, im Frühling zieht es dich wieder nach draussen.",
            "Winterabende sind da für langsames Essen und frühes Schlafen. Im Frühling ist noch früh genug wieder mehr los.",
            "Während du heute Nacht schläfst, rückt der Frühling wieder einen Tag näher.",
            "Lampen an, etwas Warmes in der Tasse. Viel mehr braucht ein Winterabend nicht.",
            "Heute musst du nichts mehr. Morgen ist ein neuer Tag, und ein etwas längerer.",
            "Winterabende sind gut zum Plänemachen. Die hellen Tage dafür sind schon unterwegs.",
            "Samenkataloge, Wanderkarten, Sommerpläne: An Winterabenden wird die helle Jahreshälfte geplant.",
            "Der Abend reicht für das Buch, den Film und frühes Schlafen. Nutz ihn, solange er dauert.",
            "Draussen kalt, drinnen warm, und das Jahr in der richtigen Richtung unterwegs. Ein guter Abend, um zu Hause zu sein.",
            "Die heutige Nacht ist ein wenig kürzer als die letzte. So geht das seit der Sonnenwende, und es summiert sich.",
            "Suppe, Decke, früh ins Bett. Abende kann der Winter immer noch.",
            "Ausruhen gehört zu dieser Jahreszeit. Der Frühling kommt von allein.",
        ],
    },
}


# ===== Also =====
#
# In the returning light the lead takes one more sign of it along, in one
# short sentence: more evidence, inside the message. Only signals listed here
# can come along; they use the same data as their own pools.

ALSO = {
    "darkest_over": {
        "en": ["Today is already longer than each of the last {darker_days} days.",
               "The {darker_days} darkest days of the winter are already over."],
        "de": ["Der heutige Tag ist schon länger als jeder der letzten {darker_days} Tage.",
               "Die {darker_days} dunkelsten Tage des Winters sind schon vorbei."],
    },
    "turned": {
        "en": ["Sunset is already {sunset_later} {minutes} later than in mid-December.",
               "Since mid-December the sunset has moved {sunset_later} {minutes} later.",
               "In the evening it already stays light {sunset_later} {minutes} longer than in mid-December."],
        "de": ["Der Sonnenuntergang ist schon {sunset_later} {minutes} später als Mitte Dezember.",
               "Seit Mitte Dezember ist der Sonnenuntergang um {sunset_later} {minutes} nach hinten gerückt.",
               "Am Abend ist es schon {sunset_later} {minutes} länger hell als Mitte Dezember."],
    },
    "since_solstice": {
        "en": ["Since the solstice the day has grown by {hours_gained}.",
               "The day is already {hours_gained} longer than at the solstice.",
               "Today has {hours_gained} more light than the shortest day had."],
        "de": ["Seit der Sonnenwende ist der Tag um {hours_gained} gewachsen.",
               "Der Tag ist schon {hours_gained} länger als zur Sonnenwende.",
               "Heute ist es {hours_gained} länger hell als am kürzesten Tag."],
    },
    "daily_gain": {
        "en": ["Today alone adds {delta} {minutes} of light.",
               "And today it stays light {delta} {minutes} longer than yesterday."],
        "de": ["Allein heute wächst der Tag um {delta} {minutes}.",
               "Und heute ist es {delta} {minutes} länger hell als gestern."],
    },
    "mornings_turned": {
        "en": ["Sunrise is at {sunrise} today, a little earlier each day.",
               "And the sun now rises a little earlier every morning."],
        "de": ["Die Sonne geht heute um {sunrise} auf, jeden Tag etwas früher.",
               "Und die Sonne geht jetzt jeden Morgen etwas früher auf."],
    },
    "sunset_milestone": {
        "en": ["And {when} the sun sets after {milestone_time}.",
               "The sun sets after {milestone_time} {when}."],
        "de": ["Und {when} geht die Sonne erst nach {milestone_time} unter.",
               "Sonnenuntergang ist {when} erst nach {milestone_time}."],
    },
    "sunrise_milestone": {
        "en": ["The sun rises before {milestone_time} {when}.",
               "And {when} the sun is up before {milestone_time}."],
        "de": ["Sonnenaufgang ist {when} schon vor {milestone_time}.",
               "Und {when} ist die Sonne schon vor {milestone_time} da."],
    },
    "hour_mark": {
        "en": ["The day passes {hours_mark} hours {when}."],
        "de": ["Und {when} dauert der Tag zum ersten Mal wieder mehr als {hours_mark} Stunden."],
    },
    "noon_sun": {
        "en": ["At noon the sun already stands {noon_gain} degrees higher in the sky than at the solstice.",
               "And the noon sun stands a little higher every day."],
        "de": ["Am Mittag steht die Sonne schon {noon_gain} Grad höher am Himmel als zur Sonnenwende.",
               "Und die Mittagssonne steht jeden Tag ein wenig höher."],
    },
    "autumn_twin": {
        "en": ["The day is as long again as on {twin_date}.",
               "No day since {twin_date} has been this long."],
        "de": ["Der Tag ist wieder so lang wie am {twin_date}.",
               "So lang wie heute war seit dem {twin_date} kein Tag mehr."],
    },
    "equinox_countdown": {
        "en": ["The equinox is {when}."],
        "de": ["Und {when} ist Tagundnachtgleiche."],
    },
    "sun_ahead": {
        # tomorrow has no {sunny_day}, which leaves the {when} line
        "en": ["And {when} there are about {sun_hours} {hours} of sun.",
               "And {sunny_day} brings about {sun_hours} {hours} of sun.",
               "About {sun_hours} {hours} of sun are forecast for {sunny_day}."],
        "de": ["Und {when} gibt es etwa {sun_hours} {hours} Sonne.",
               "Und der {sunny_day} bringt etwa {sun_hours} {hours} Sonne.",
               "Für {sunny_day} sind etwa {sun_hours} {hours} Sonne angesagt."],
    },
    "sunny_week": {
        "en": ["The next seven days bring about {week_hours} hours of sun, after {past_week_hours} in the last seven."],
        "de": ["Die nächsten sieben Tage bringen etwa {week_hours} Stunden Sonne, nach {past_week_hours} in den letzten sieben."],
    },
    "warming": {
        "en": ["And in a few days it will be about {temp_change}°C milder."],
        "de": ["Und in ein paar Tagen wird es etwa {temp_change}°C milder."],
    },
    "uv_strength": {
        "en": ["And the midday sun is getting stronger: the UV index reaches {uv} today."],
        "de": ["Und die Mittagssonne wird kräftiger: Der UV-Index erreicht heute {uv}."],
    },
}
