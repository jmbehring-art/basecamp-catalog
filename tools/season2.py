"""Season 2 „Unter dem Meer“ in source.json eintragen. Aufruf: python tools/season2.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CH = ['power', 'rope', 'nav', 'shelter', 'water', 'food']
POS = [(0.27, 0.78, 0.34), (0.56, 0.86, 0.26), (0.82, 0.72, 0.22), (0.62, 0.62, 0.34), (0.2, 0.94, 0.3), (0.45, 0.52, 0.3)]

CAMPS = [
    dict(id='harbor', title='Forschungshafen', intro='Ein kleiner Hafen am Ende der Welt. Hier beginnt die Reise unter das Meer.', outro='Das Forschungsschiff ist startklar! Ein Funksignal ruft aus der Tiefe.',
         tasks=[('quay', 'Kaimauer ausbessern'), ('crane', 'Hafenkran aufstellen'), ('warehouse', 'Lagerhalle einrichten'), ('ship', 'Forschungsschiff ausrüsten'), ('lighthouse', 'Leuchtturm reparieren'), ('radio', 'Funkstation aufbauen')],
         chain=('art_harbor', 'Hafenfunde', '#3d7fa8', [('Alte Glasflasche', '🍾'), ('Messingschraube', '🔩'), ('Schiffsglocke', '🔔'), ('Fernrohr', '🔭'), ('Sextant', '🧭'), ('Logbuch', '📔'), ('Buddelschiff', '⛵'), ('Goldener Anker', '⚓')]),
         museum='Der goldene Anker aus dem alten Hafenbecken. Er gehörte dem ersten Schiff, das hier je ablegte.',
         story={'start': [('albrecht', 'Viktors Seite zeigt eine Stadt unter dem Meer. Und am Rand steht in alter Handschrift ein Name: Helene.'), ('lena', 'Wer ist Helene, Professor?'), ('albrecht', 'Das … erzähle ich euch später. Erst brauchen wir ein Schiff.')],
                'quay': [('tom', 'Die Kaimauer hält wieder. Jetzt kann hier auch ein großes Schiff anlegen.'), ('mira', 'Die Möwen finden das auch gut. Sie sitzen schon in Reihe.')],
                'crane': [('tom', 'Der Kran läuft! Damit heben wir sogar das Tauchboot an Bord.'), ('lena', 'Langsam, Tom. Ganz langsam.')],
                'warehouse': [('mira', 'Die Lagerhalle ist voll: Taucheranzüge, Lampen, Proviant für Wochen.'), ('viktor', 'Und Kekse. Ich habe extra viele mitgebracht. Für Tom.')],
                'ship': [('lena', 'Das Forschungsschiff ist ausgerüstet. Es heißt „Morgenstern“.'), ('albrecht', 'Morgenstern … so hieß auch Helenes Schiff.')],
                'lighthouse': [('mira', 'Der Leuchtturm leuchtet wieder. Der alte Wärter hat vor Freude geweint.'), ('tom', 'Er sagt, vor dreißig Jahren war schon einmal eine Forscherin hier. Mit rotem Schal.')],
                'radio': [('tom', 'Die Funkstation läuft. Moment … da kommt ein Signal. Sehr alt, sehr schwach.'), ('albrecht', 'Das ist Morsecode. Ein einziger Buchstabe, immer wieder: H.')]},
         visit=('albrecht', 'Von diesem Hafen aus ist Helene damals aufgebrochen. Jetzt verstehe ich, warum ich so lange nicht hierher wollte.'),
         img=dict(scene='a small cosy research harbour at the edge of the sea with a stone quay, a red and white lighthouse on the rocks, fishing huts, gentle waves and seagulls, a bright morning sky, a few wooden supply crates on the quay in the foreground',
                  pal='sea blue, white, warm red, sand and fresh green', board='a smooth top-down view of weathered wooden harbour planks with a few ropes, small puddles and shimmering fish scales',
                  parts=['a repaired stone quay wall with iron mooring rings', 'a small yellow harbour crane with a hook', 'a wooden warehouse with a big open door and stacked crates', 'a white research ship with a blue stripe and a small crane on deck', 'a red and white striped lighthouse with a glowing lamp', 'a small radio hut with a tall antenna and a solar panel'],
                  ftheme='finds from an old harbour basin', finds=['an old green glass bottle', 'a big brass screw', 'a ship bell with a rope', 'a brass spyglass', 'a brass sextant', 'an old leather logbook with a ribbon', 'a ship in a bottle', 'a shining golden anchor'])),
    dict(id='wreck', title='Schiffswrack', intro='Auf dem Meeresgrund liegt ein altes Segelschiff. Das Signal kam aus seiner Nähe.', outro='Im Wrack lag Helenes Tagebuch. Es führt in die Tangwälder.',
         tasks=[('buoy', 'Bojen setzen'), ('divebase', 'Tauchbasis verankern'), ('floodlights', 'Unterwasserlampen aufstellen'), ('hull', 'Rumpf sichern'), ('cargo', 'Ladung bergen'), ('cabin', 'Kapitänskajüte öffnen')],
         chain=('art_wreck', 'Wrackfunde', '#6b8fa3', [('Rostiger Nagel', '📌'), ('Kanonenkugel', '⚫'), ('Silbermünze', '🪙'), ('Kompass', '🧭'), ('Taschenuhr', '⏱️'), ('Schatztruhe', '🧰'), ('Galionsfigur', '🧜'), ('Kapitänsdegen', '⚔️')]),
         museum='Der Degen des Kapitäns aus dem alten Segelwrack. Auf der Klinge ist ein Stern eingraviert – ein Morgenstern.',
         story={'start': [('mira', 'Ein echtes Segelschiff auf dem Meeresgrund! Ich gehe als Erste runter.'), ('viktor', 'Vorsicht. Die Geier haben auch Tauchboote. Und sie hören den Funk mit.')],
                'buoy': [('tom', 'Die Bojen schwimmen. Jetzt weiß jedes Schiff, dass hier getaucht wird.'), ('lena', 'Und jedes Schiff weiß, wo wir sind. Auch die Geier.')],
                'divebase': [('lena', 'Die Tauchbasis ist verankert. Von hier aus sind wir in einer Minute am Wrack.'), ('mira', 'Ein Schwarm silberner Fische wohnt schon darin.')],
                'floodlights': [('tom', 'Die Lampen leuchten. Jetzt sieht man das ganze Wrack.'), ('mira', 'Am Bug steht ein Name: „Morgenstern“.')],
                'hull': [('viktor', 'Der Rumpf ist gesichert. Wir können hinein.'), ('lena', 'Gut gemacht, Viktor.')],
                'cargo': [('mira', 'Die Ladung ist geborgen: Kisten mit alten Messgeräten.'), ('albrecht', 'Das sind Helenes Instrumente. Ich erkenne ihre Beschriftung.')],
                'cabin': [('lena', 'Die Kajüte ist offen. Ein Tagebuch, ganz trocken in einer Blechdose.'), ('albrecht', 'Helenes letzter Eintrag: „Ich folge den Tangwäldern nach Süden. Niemand darf die Stadt finden, bevor ich sie verstehe.“')]},
         visit=('mira', 'Die silbernen Fische wohnen immer noch im Wrack. Sie kennen uns schon.'),
         img=dict(scene='a calm sunlit sea floor with white sand and rocks, an old wooden sailing ship wreck lying on its side in the back centre, soft light rays from the surface, small colourful fish, some seaweed, a few metal supply crates on the sand in the foreground, everything clearly underwater',
                  pal='turquoise, deep blue, sand, weathered brown and soft gold', board='a smooth top-down view of white sea floor sand with ripples, small shells and light patterns from the water surface',
                  parts=['two yellow marker buoys with flags on chains', 'a small round underwater dive base with a hatch and porthole windows', 'a row of underwater flood lights on tripods', 'the side of an old wooden ship hull braced with metal supports', 'a net full of salvaged wooden crates and barrels', 'an open captain cabin door with brass fittings and a lantern inside'],
                  ftheme='finds from an old sailing ship wreck', finds=['a rusty iron nail', 'a black iron cannonball', 'an old silver coin', 'a brass compass with green patina', 'a golden pocket watch', 'a small treasure chest with coins', 'a carved wooden figurehead of a woman with a star', 'a captain sword with a star engraved on the blade'])),
    dict(id='kelp', title='Tangwald', intro='Riesige Tangpflanzen wiegen sich wie ein Wald unter Wasser. Irgendwo darin liegt Helenes Spur.', outro='Ein alter Messpfahl im Tang zeigt nach Süden, ins Eis.',
         tasks=[('divepath', 'Tauchpfad markieren'), ('glassdome', 'Glaskuppel errichten'), ('seagarden', 'Seegarten anlegen'), ('otters', 'Otterstation bauen'), ('cameras', 'Unterwasserkameras aufstellen'), ('pillar', 'Messpfahl freilegen')],
         chain=('art_kelp', 'Tangfunde', '#3f9a6e', [('Tangblatt', '🌿'), ('Seeigel', '🦔'), ('Seestern', '⭐'), ('Perlmuttscheibe', '🐚'), ('Messingboje', '🛟'), ('Tangkorb', '🧺'), ('Otterfigur', '🦦'), ('Smaragdkrone', '👑')]),
         museum='Die Smaragdkrone aus dem Tangwald. Die Otter haben sie jahrelang in ihrem Bau versteckt.',
         story={'start': [('albrecht', 'Helene schrieb, dass sie den Tangwäldern nach Süden folgt. Also folgen wir auch.'), ('tom', 'Ein Wald unter Wasser. Ich wusste gar nicht, dass es so etwas gibt.')],
                'divepath': [('lena', 'Der Tauchpfad ist markiert. Ohne ihn verirrt man sich hier sofort.'), ('mira', 'Und die Fische schwimmen jetzt auch brav die Leinen entlang.')],
                'glassdome': [('tom', 'Die Glaskuppel steht! Drinnen arbeiten wir ohne Taucherhelm.'), ('viktor', 'Sehr gemütlich. Fast wie ein Wohnzimmer unter Wasser.')],
                'seagarden': [('mira', 'Der Seegarten wächst. Die Muscheln filtern das Wasser ganz klar.'), ('lena', 'Und wir haben frisches Seegras zum Essen. Na ja, Tom vielleicht nicht.')],
                'otters': [('mira', 'Die Otter besuchen uns jeden Morgen. Einer hat mir einen Stein geschenkt!'), ('tom', 'Der Stein hat eingeritzte Zeichen. Wie auf Helenes Instrumenten.')],
                'cameras': [('tom', 'Die Kameras laufen. Heute Nacht ist ein dunkles U-Boot vorbeigefahren. Ohne Licht.'), ('viktor', 'Die Geier. Sie suchen dasselbe wie wir.')],
                'pillar': [('lena', 'Der Messpfahl ist freigelegt. Er misst seit dreißig Jahren!'), ('albrecht', 'Helene hat ihn gebaut. Seine letzten Daten zeigen nach Süden – zum Eismeer.')]},
         visit=('mira', 'Die Otter erkennen uns wieder. Der kleine mit dem hellen Fleck bringt mir immer noch Steine.'),
         img=dict(scene='a tall underwater kelp forest with long golden-green kelp stalks swaying, sunlight shining down through the water, a sandy clearing in the middle ground, small fish, a few metal supply crates on the sand in the foreground, everything clearly underwater',
                  pal='golden green, deep teal, sand and sunlit gold', board='a smooth top-down view of sandy sea floor with kelp holdfasts, small pebbles and drifting kelp leaves',
                  parts=['a marked dive path with small glowing posts and a guide rope', 'a transparent glass dome habitat on the sea floor', 'a small underwater garden with mussels and seagrass in frames', 'a small wooden otter platform with ropes at the water surface', 'two underwater cameras on tripods with lights', 'an old metal measuring pillar overgrown with seaweed and a small blinking light'],
                  ftheme='finds from an underwater kelp forest', finds=['a single green kelp leaf', 'a purple sea urchin', 'an orange starfish', 'a shimmering mother of pearl disc', 'a small brass buoy', 'a woven basket of kelp', 'a carved wooden sea otter figurine', 'a crown of emerald green sea glass and pearls'])),
    dict(id='icesea', title='Eismeer', intro='Eisberge treiben im dunklen Wasser. Unter dem Eis leuchtet etwas.', outro='Im Eisdepot lag Helenes Lampe. Sie leuchtet nur in einer bestimmten Bucht.',
         tasks=[('icehut', 'Eishütte aufstellen'), ('divehole', 'Tauchloch bohren'), ('dogsled', 'Hundeschlitten bereitmachen'), ('weather', 'Wetterstation bauen'), ('icebreaker', 'Eisbrecher anlegen'), ('depot', 'Eisdepot öffnen')],
         chain=('art_icesea', 'Eismeerfunde', '#8fc3e0', [('Eissplitter', '🧊'), ('Walrosszahn', '🦷'), ('Robbenschnitzerei', '🦭'), ('Silberne Schneeflocke', '❄️'), ('Polarlichtstein', '🌌'), ('Kompass aus Bein', '🧭'), ('Narwalhorn', '🦄'), ('Polarsternkrone', '✨')]),
         museum='Die Polarsternkrone aus dem Eisdepot. Sie leuchtet in der Nacht wie das Nordlicht.',
         story={'start': [('tom', 'Eisberge! Und ich dachte, der Gletscher war kalt.'), ('lena', 'Helenes Daten führen unter das Eis. Wir brauchen ein Lager auf der Scholle.')],
                'icehut': [('lena', 'Die Eishütte steht. Drinnen ist es warm, draußen pfeift der Wind.'), ('viktor', 'Ich habe Tee gekocht. Sogar Buttertee, wie im Kloster.')],
                'divehole': [('tom', 'Das Tauchloch ist gebohrt. Das Wasser ist eiskalt und glasklar.'), ('mira', 'Unter uns schwimmen Robben. Sie schauen ganz neugierig.')],
                'dogsled': [('mira', 'Die Schlittenhunde sind startklar. Der Leithund heißt Kompass.'), ('tom', 'Kompass mag mich. Endlich ein Tier, das mich mag!')],
                'weather': [('tom', 'Die Wetterstation läuft. Morgen kommt ein Sturm.'), ('lena', 'Dann tauchen wir heute noch.')],
                'icebreaker': [('lena', 'Der Eisbrecher hat angelegt. Jetzt können wir notfalls schnell weg.'), ('viktor', 'Gut so. Die Geier haben ihr U-Boot ganz in der Nähe versteckt.')],
                'depot': [('mira', 'Ein Depot im Eis! Mit Helenes Namen auf der Kiste.'), ('albrecht', 'Darin liegt eine Lampe und ein Zettel: „Sie leuchtet nur in der Bucht der Lichter.“')]},
         visit=('tom', 'Kompass der Schlittenhund wedelt immer noch, wenn er mich sieht. Wenigstens einer.'),
         img=dict(scene='a frozen polar sea with floating icebergs and a large flat ice floe in the middle, dark blue water between the ice, a soft pink and violet polar sky with a faint northern light, a few wooden supply crates on the ice in the foreground',
                  pal='ice blue, white, deep navy, soft pink and violet', board='a smooth top-down view of a flat ice floe with snow drifts, small cracks and patches of dark blue water',
                  parts=['a small red insulated ice hut with a chimney', 'a round dive hole in the ice with a ladder and a small tripod winch', 'a wooden dog sled with blankets and a friendly husky', 'a small weather station with a wind vane and antenna on the ice', 'a red icebreaker ship moored at the ice edge', 'an opened ice depot with a metal box and old equipment frozen in the ice'],
                  ftheme='finds from a frozen polar sea', finds=['a clear ice shard', 'a walrus tusk', 'a small carved seal figurine', 'a silver snowflake brooch', 'a stone glowing with northern light colours', 'a compass carved from bone', 'a long spiral narwhal horn', 'a crown with a shining polar star'])),
    dict(id='glowbay', title='Bucht der Lichter', intro='In dieser Bucht leuchtet das Meer nachts blau. Helenes Lampe flackert, sobald wir ankommen.', outro='Die Lampe zeigt den Weg in eine Grotte unter den Klippen.',
         tasks=[('jetty', 'Holzsteg bauen'), ('campfire', 'Lagerfeuer am Strand'), ('kayaks', 'Kajaks bereitlegen'), ('glowlab', 'Leuchtlabor einrichten'), ('nets', 'Schutznetze spannen'), ('lamp', 'Helenes Lampe aufstellen')],
         chain=('art_glowbay', 'Leuchtfunde', '#4fd1c5', [('Leuchtalge', '💧'), ('Glühschnecke', '🐌'), ('Leuchtqualle', '🪼'), ('Mondmuschel', '🌙'), ('Lichtperle', '⚪'), ('Glaslaterne', '🏮'), ('Sternenfisch aus Glas', '🐠'), ('Krone der Lichter', '💫')]),
         museum='Die Krone der Lichter. In der Dunkelheit leuchtet sie so blau wie die Bucht.',
         story={'start': [('mira', 'Das Meer leuchtet! Jede Welle glitzert blau.'), ('albrecht', 'Helene hat davon erzählt, als wir Kinder waren. Ich habe ihr nie geglaubt.')],
                'jetty': [('tom', 'Der Holzsteg steht. Nachts leuchtet das Wasser unter jedem Schritt.'), ('mira', 'Ich gehe nie wieder schlafen.')],
                'campfire': [('lena', 'Das Lagerfeuer brennt. Zeit für Geschichten.'), ('albrecht', 'Dann erzähle ich euch von Helene. Sie ist meine große Schwester. Vor dreißig Jahren ist sie nicht zurückgekommen.')],
                'kayaks': [('viktor', 'Die Kajaks liegen bereit. Ich paddle mit Tom.'), ('tom', 'Diesmal paddelst du, Viktor.')],
                'glowlab': [('mira', 'Im Leuchtlabor untersuche ich die leuchtenden Algen. Sie sind wunderschön.'), ('lena', 'Und harmlos, hoffe ich.')],
                'nets': [('lena', 'Die Schutznetze hängen. Die Geier kommen nicht unbemerkt in die Bucht.'), ('tom', 'Ein Netz hat schon etwas gefangen: eine Mütze mit einem Geier darauf.')],
                'lamp': [('albrecht', 'Helenes Lampe leuchtet! Ihr Licht zeigt auf die Klippen.'), ('mira', 'Unter den Klippen ist eine Öffnung. Eine Grotte – unter Wasser.')]},
         visit=('albrecht', 'Hier am Feuer habe ich euch zum ersten Mal von Helene erzählt. Die Bucht leuchtet immer noch für sie.'),
         img=dict(scene='a calm tropical bay at night with softly glowing blue bioluminescent water, a sandy beach, dark cliffs on the right, a starry sky with a crescent moon, palm silhouettes, a few wooden supply crates on the sand in the foreground',
                  pal='glowing cyan, deep night blue, silver moonlight and warm fire orange', board='a smooth top-down view of dark wet sand at night with tiny glowing blue specks and small shells',
                  parts=['a short wooden jetty with small lanterns', 'a cosy beach campfire with logs to sit on', 'two colourful kayaks with paddles on the sand', 'a small white lab tent with glowing jars on a table', 'tall protective nets on poles reaching into the water', 'an old brass lamp on a stand shining a bright beam of light'],
                  ftheme='glowing finds from a bioluminescent bay', finds=['a drop of glowing blue algae', 'a small glowing sea snail', 'a softly glowing jellyfish', 'a crescent shaped moon shell', 'a pearl giving off soft light', 'a little glass lantern', 'a glass fish glowing with star patterns', 'a crown made of glowing blue crystals'])),
    dict(id='grotto', title='Unterwassergrotten', intro='Unter den Klippen beginnt ein Labyrinth aus Grotten. Die Wände sind voller Zeichen.', outro='Am Ende der Grotte führt ein warmer Strom zu einem Vulkan unter dem Meer.',
         tasks=[('airpocket', 'Luftblase sichern'), ('guideline', 'Führungsleine spannen'), ('torches', 'Unterwasserfackeln setzen'), ('minisub', 'Mini-U-Boot einsetzen'), ('mural', 'Wandbilder kopieren'), ('grottogate', 'Grottentor öffnen')],
         chain=('art_grotto', 'Grottenfunde', '#2f6f8f', [('Tropfstein', '🪨'), ('Grottenperle', '⚪'), ('Muschelkette', '📿'), ('Steinfisch', '🐟'), ('Schildkrötenfigur', '🐢'), ('Bronzespiegel', '🪞'), ('Delfinamulett', '🐬'), ('Krone des Meeres', '🔱')]),
         museum='Die Krone des Meeres aus der tiefsten Grotte. Auf ihr ist dieselbe Stadt abgebildet wie auf Viktors Seite.',
         story={'start': [('lena', 'Ein Labyrinth unter Wasser. Wir arbeiten nur mit Leine und zu zweit.'), ('viktor', 'Und wir lassen nichts liegen. Die Geier folgen uns.')],
                'airpocket': [('tom', 'In der Grotte ist eine Luftblase! Man kann sogar den Helm abnehmen.'), ('mira', 'Und an der Decke sind Zeichnungen. Von einer Stadt mit Türmen.')],
                'guideline': [('lena', 'Die Führungsleine ist gespannt. Jetzt findet jeder zurück.'), ('tom', 'Ich halte mich trotzdem an Viktor fest.')],
                'torches': [('mira', 'Die Fackeln brennen unter Wasser! Ein alter Tauchertrick.'), ('albrecht', 'Helene hat diesen Trick erfunden. Ihr seid auf dem richtigen Weg.')],
                'minisub': [('tom', 'Das Mini-U-Boot passt genau durch die Gänge.'), ('lena', 'Gut. Dann sieht es sich die engen Stellen zuerst an.')],
                'mural': [('mira', 'Die Wandbilder sind kopiert. Sie erzählen von einer Stadt, die vor langer Zeit versank.'), ('albrecht', 'Thalassa. Helene hat ihr ganzes Leben nach ihr gesucht.')],
                'grottogate': [('lena', 'Das Grottentor ist offen. Dahinter fließt warmes Wasser.'), ('viktor', 'Warmes Wasser in der Tiefe bedeutet nur eines: ein Vulkan.')]},
         visit=('lena', 'Die Führungsleine hängt noch. Ohne sie wären wir hier nie wieder herausgekommen.'),
         img=dict(scene='a mysterious underwater grotto with arched rock walls covered in faint ancient carvings, shafts of blue light from cracks above, an air bubble shimmering near the ceiling, a sandy floor, a few metal supply crates on the sand in the foreground, everything clearly underwater',
                  pal='deep blue, teal, stone grey and warm torch gold', board='a smooth top-down view of a rocky grotto floor with sand, small pebbles and patches of blue light',
                  parts=['a shimmering air pocket under a rock ledge with a small platform', 'a guide rope stretched between metal posts', 'underwater torches glowing with orange flames on stands', 'a small round yellow mini submarine with a big window', 'a stone wall with ancient carved pictures of a city with towers', 'an ancient stone gate with spiral carvings, slightly open'],
                  ftheme='ancient finds from underwater grottoes', finds=['a small stalactite piece', 'a round grotto pearl', 'a necklace of small shells', 'a carved stone fish', 'a small stone turtle figurine', 'a polished bronze mirror', 'a silver dolphin amulet', 'a crown of the sea in gold and blue shaped like a trident'])),
    dict(id='seavolcano', title='Unterwasservulkan', intro='Ein Vulkan am Meeresgrund, aus dem warmes Wasser sprudelt. Hier wird es eng mit den Geiern.', outro='Die Geier sind abgezogen. Und hinter dem Vulkan schimmern weiße Türme.',
         tasks=[('vents', 'Heiße Quellen messen'), ('shieldwall', 'Schutzschild bauen'), ('deepdome', 'Tiefseekuppel verankern'), ('cables', 'Stromkabel verlegen'), ('sonar', 'Sonar aufbauen'), ('cratergate', 'Kratertor erforschen')],
         chain=('art_seavolcano', 'Vulkanmeerfunde', '#c2553a', [('Lavakiesel', '🪨'), ('Schwefelkristall', '💛'), ('Röhrenwurm-Figur', '🪱'), ('Basaltkugel', '⚫'), ('Glühender Stein', '🔥'), ('Bronzekessel', '🫕'), ('Feuerkoralle', '🪸'), ('Herz der Tiefe', '❤️‍🔥')]),
         museum='Das Herz der Tiefe, ein warmer roter Stein aus dem Krater. Er pocht wie ein Herz.',
         story={'start': [('tom', 'Ein Vulkan unter Wasser. Natürlich. Was auch sonst.'), ('lena', 'Ruhig bleiben, Tom. Wir messen zuerst.')],
                'vents': [('mira', 'Die heißen Quellen sind gemessen. Hier leben Krebse, die es nirgendwo sonst gibt.'), ('tom', 'Die sind wirklich hübsch. Für Krebse.')],
                'shieldwall': [('lena', 'Der Schutzschild steht. Falls der Vulkan unruhig wird, sind wir sicher.'), ('viktor', 'Und die Geier sind hier nicht willkommen.')],
                'deepdome': [('tom', 'Die Tiefseekuppel ist verankert. Wir wohnen jetzt auf dem Meeresgrund!'), ('mira', 'Die Aussicht ist unglaublich.')],
                'cables': [('tom', 'Die Kabel liegen. Der Vulkan liefert Strom für das ganze Lager.'), ('lena', 'Saubere Energie aus der Tiefe. Helene hätte das gefallen.')],
                'sonar': [('mira', 'Das Sonar zeigt ein großes U-Boot direkt neben uns.'), ('viktor', 'Die Geier. Ich rede mit ihnen. Ich kenne ihren Anführer noch von früher.')],
                'cratergate': [('viktor', 'Ich habe ihnen gesagt, die Stadt liegt im Norden. Sie ziehen ab.'), ('lena', 'Und in Wahrheit? … Hinter dem Krater schimmern weiße Türme. Thalassa.')]},
         visit=('viktor', 'Hier habe ich den Geiern den falschen Weg gezeigt. Mein bester Schwindel – und mein letzter.'),
         img=dict(scene='an underwater volcano on the deep sea floor with dark rock, warm glowing orange vents and rising bubbles, red tube worms and white crabs, a faint view of white towers far in the back, a few metal supply crates on dark sand in the foreground, everything clearly underwater',
                  pal='deep navy, glowing orange, dark basalt grey and white', board='a smooth top-down view of dark volcanic sea floor with small warm glowing cracks, pebbles and tiny white crabs',
                  parts=['a measuring device on a tripod over a bubbling hot vent', 'a curved metal protective shield wall', 'a round deep sea habitat dome with lit windows on legs', 'thick glowing power cables on the sea floor with a junction box', 'a sonar station with a round dish and blinking lights', 'an ancient stone gate set into the volcano crater wall, glowing from inside'],
                  ftheme='finds from an underwater volcano', finds=['a small dark lava pebble', 'a yellow sulphur crystal', 'a little figurine of a red tube worm', 'a smooth black basalt sphere', 'a softly glowing hot stone', 'an old bronze cauldron', 'a branch of fiery red coral', 'a deep red glowing gemstone shaped like a heart'])),
    dict(id='thalassa', title='Versunkene Stadt', intro='Thalassa! Weiße Türme, Säulen und Treppen, seit Jahrtausenden unter dem Meer.', outro='Auf dem Thron lag eine Nachricht von Helene. Sie wartet im Graben.',
         tasks=[('market', 'Marktplatz freiräumen'), ('fountain2', 'Brunnen reinigen'), ('columns', 'Säulen aufrichten'), ('archive', 'Archiv betreten'), ('statue2', 'Statue bergen'), ('palace', 'Palast öffnen')],
         chain=('art_thalassa', 'Thalassa-Funde', '#d9b65a', [('Marmorsplitter', '🪨'), ('Mosaikstein', '🟦'), ('Tonamphore', '🏺'), ('Goldmünze', '🪙'), ('Wachstafel', '📜'), ('Marmorbüste', '🗿'), ('Goldener Dreizack', '🔱'), ('Krone von Thalassa', '👑')]),
         museum='Die Krone von Thalassa aus dem Palast der versunkenen Stadt. Helene hat sie zuerst gesehen – und an ihrem Platz gelassen.',
         story={'start': [('albrecht', 'Thalassa. Ich kann es nicht glauben. Helene hatte recht.'), ('mira', 'Weiße Türme, Treppen, Mosaike … alles unter Wasser!')],
                'market': [('lena', 'Der Marktplatz ist freigeräumt. Hier haben früher tausende Menschen gelebt.'), ('tom', 'Und jetzt wohnen hier Seepferdchen.')],
                'fountain2': [('mira', 'Der Brunnen ist gereinigt. Sein Mosaik zeigt eine Frau mit rotem Schal.'), ('albrecht', 'Das Mosaik ist ganz neu. Jemand hat es nachträglich eingesetzt.')],
                'columns': [('viktor', 'Die Säulen stehen wieder. Mit Toms Kran wäre es leichter gewesen.'), ('tom', 'Den hast du doch versteckt!')],
                'archive': [('mira', 'Im Archiv liegen zwischen alten Tafeln moderne Notizbücher.'), ('albrecht', 'Helenes Handschrift. Die letzte Seite ist erst fünf Jahre alt.')],
                'statue2': [('lena', 'Die Statue ist geborgen. Sie zeigt auf den tiefen Graben hinter der Stadt.'), ('viktor', 'Fünf Jahre alt, die Notiz? Dann könnte sie …')],
                'palace': [('albrecht', 'Der Palast ist offen. Auf dem Thron liegt eine Nachricht, für mich.'), ('mira', '„Lieber Bruder. Wenn du das liest, komm in den Graben. Ich warte auf dich. H.“')]},
         visit=('albrecht', 'Thalassa. Jedes Mal hier denke ich an Helene als Kind, wie sie mir von dieser Stadt erzählte.'),
         img=dict(scene='a beautiful sunken ancient city on the sea floor with white marble towers, columns and stairs covered in soft corals, a palace with a dome in the back centre, schools of fish, soft blue light from above, a few metal supply crates on a marble square in the foreground, everything clearly underwater',
                  pal='white marble, soft gold, turquoise, coral pink and deep blue', board='a smooth top-down view of an old marble mosaic floor under water with small corals, sand and a few shells',
                  parts=['a cleared ancient market square with a mosaic and small stone stalls', 'a marble fountain with a mosaic of a woman with a red scarf', 'three white marble columns standing upright with scaffolding', 'a grand archive door with shelves of stone tablets behind it', 'a marble statue of a woman pointing forward, on a pedestal', 'the entrance of a marble palace with a golden dome and open doors'],
                  ftheme='treasures from a sunken ancient city', finds=['a small piece of white marble', 'a blue mosaic tile', 'a clay amphora', 'an ancient gold coin', 'a wax tablet with a stylus, without readable writing', 'a marble bust of a woman', 'a golden trident', 'a magnificent golden crown with pearls and a blue gem'])),
    dict(id='trench', title='Tiefseegraben', intro='Der tiefste Ort, den das Team je gesehen hat. Hier unten ist es dunkel, kalt und still.', outro='Ganz unten leuchtet ein Licht – aus einer Station, die auf keiner Karte steht.',
         tasks=[('deeplift', 'Tiefenaufzug bauen'), ('beacons', 'Leuchtbojen setzen'), ('pressure', 'Druckkammer einrichten'), ('rover', 'Tiefseerover starten'), ('relay', 'Funkrelais verankern'), ('ledge', 'Felsvorsprung erreichen')],
         chain=('art_trench', 'Tiefseefunde', '#5a4fb0', [('Manganknolle', '⚫'), ('Tiefseeschwamm', '🧽'), ('Laternenfisch-Figur', '🐟'), ('Glasschwamm', '🔮'), ('Leuchtkoralle', '🪸'), ('Tiefseeperle', '⚪'), ('Kristallqualle', '🪼'), ('Stern der Tiefe', '🌟')]),
         museum='Der Stern der Tiefe, ein Kristall vom Grund des Grabens. Er funkelt ganz ohne Licht.',
         story={'start': [('lena', 'Der Graben ist tiefer als jeder Berg hoch. Wir gehen Schritt für Schritt.'), ('albrecht', 'Ich komme mit hinunter. Diesmal bleibe ich nicht im Funkraum.')],
                'deeplift': [('tom', 'Der Tiefenaufzug läuft. Langsam, aber sicher.'), ('albrecht', 'Je tiefer wir kommen, desto ruhiger werde ich. Seltsam, oder?')],
                'beacons': [('mira', 'Die Leuchtbojen zeigen den Weg nach unten, wie eine Lichterkette.'), ('tom', 'Und ein Fisch mit eigener Laterne schwimmt neben uns her!')],
                'pressure': [('lena', 'Die Druckkammer ist fertig. Ohne sie könnten wir hier nicht arbeiten.'), ('viktor', 'Ich habe sie dreimal geprüft. Für den Professor.')],
                'rover': [('tom', 'Der Rover findet … Fußspuren von Tauchstiefeln!'), ('mira', 'Ganz frische. Hier unten war heute schon jemand.')],
                'relay': [('tom', 'Das Funkrelais steht. Und da ist es wieder: H. H. H.'), ('albrecht', 'Diesmal antworte ich. „Helene. Ich bin da.“')],
                'ledge': [('lena', 'Wir sind am Vorsprung. Unter uns liegt ein Licht.'), ('mira', 'Eine Station mit hellen Fenstern! Und hinter einem Fenster winkt jemand mit einem roten Schal.')]},
         visit=('mira', 'Der kleine Laternenfisch schwimmt immer noch neben dem Aufzug her. Er wartet wohl auf uns.'),
         img=dict(scene='a very deep dark ocean trench with steep rock walls disappearing into darkness, glowing deep sea creatures, drifting marine snow, a faint warm light glowing far below in the centre, a rocky ledge in the foreground with a few metal supply crates, everything clearly underwater',
                  pal='deep indigo, black blue, glowing cyan and soft warm yellow', board='a smooth top-down view of a dark rocky deep sea floor with fine silt, small glowing specks and pebbles',
                  parts=['a sturdy metal deep sea elevator cage hanging on a cable', 'a row of glowing beacon buoys on chains', 'a small round pressure chamber with a heavy hatch', 'a small yellow deep sea rover on tracks with lights', 'a radio relay tower anchored on the rock with blinking lights', 'a safe rock ledge platform with railings and a lamp'],
                  ftheme='finds from the deepest ocean trench', finds=['a black manganese nodule', 'a small deep sea sponge', 'a tiny figurine of a lantern fish', 'a delicate glass sponge', 'a branch of glowing deep sea coral', 'a large dark deep sea pearl', 'a crystal clear jellyfish figurine', 'a radiant star shaped crystal glowing in the dark'])),
    dict(id='helene', title='Helenes Station', intro='Eine Forschungsstation am Grund des Meeres. Dreißig Jahre lang hat hier jemand gewartet.', outro='Helene ist wieder bei ihrem Bruder. Und sie hat eine Karte von Orten, die noch niemand gesehen hat.',
         tasks=[('airlock', 'Andockschleuse öffnen'), ('greenhouse', 'Gewächshaus reparieren'), ('notebooks', 'Bibliothek ordnen'), ('galley', 'Kombüse einrichten'), ('panorama', 'Panoramafenster reinigen'), ('reunion', 'Helene begrüßen')],
         chain=('art_helene', 'Stationsfunde', '#e07a8a', [('Messbecher', '🧪'), ('Tagebuchseite', '📄'), ('Rotes Garnknäuel', '🧶'), ('Teekanne', '🫖'), ('Muschelsammlung', '🐚'), ('Fotoalbum', '📔'), ('Roter Schal', '🧣'), ('Kompass der Geschwister', '🧭')]),
         museum='Der Kompass der Geschwister. Albrecht und Helene haben ihn als Kinder gefunden – jetzt zeigt er wieder nach Hause.',
         story={'start': [('albrecht', 'Dreißig Jahre. Ich weiß gar nicht, was ich sagen soll.'), ('lena', 'Sie müssen nichts sagen, Professor. Wir öffnen erst einmal die Schleuse.')],
                'airlock': [('tom', 'Die Schleuse ist offen. Drinnen riecht es nach Tee!'), ('mira', 'Und nach frischem Brot? Hier unten?')],
                'greenhouse': [('mira', 'Das Gewächshaus ist repariert. Tomaten, Kräuter, sogar Erdbeeren – am Meeresgrund!'), ('helene', 'Dreißig Jahre Übung. Und viel Geduld.')],
                'notebooks': [('lena', 'Die Bibliothek ist geordnet. Dreißig Jahre Notizbücher über das Meer.'), ('helene', 'Ich habe alles aufgeschrieben. Für den Tag, an dem jemand kommt.')],
                'galley': [('tom', 'Die Kombüse ist eingerichtet. Heute koche ich für alle.'), ('helene', 'Endlich kocht mal jemand anderes. Danke, Tom.')],
                'panorama': [('mira', 'Das Panoramafenster ist sauber. Draußen schwimmen Laternenfische wie Sterne.'), ('helene', 'Deshalb bin ich so lange geblieben. Aber jetzt ist es Zeit, wieder hinaufzufahren.')],
                'reunion': [('albrecht', 'Helene. Du bist es wirklich.'), ('helene', 'Hallo, kleiner Bruder. Du hast lange gebraucht.'), ('lena', 'Helene hat uns ihre Karte gezeigt: Orte über dem Meer und in den Wolken, die noch niemand gesehen hat. Unsere nächste Reise beginnt.')]},
         visit=('helene', 'Mein Gewächshaus wächst immer noch. Kommt, ich habe Erdbeeren für euch.'),
         img=dict(scene='a cosy hidden research station on the deep sea floor made of round connected domes with warm yellow lit windows, a small greenhouse dome with plants, glowing fish around it, soft blue darkness, a few metal supply crates on the sand in the foreground, everything clearly underwater',
                  pal='warm yellow light, deep blue, soft teal and cosy red', board='a smooth top-down view of a clean sandy sea floor around a station with small pebbles, shells and soft warm light spots',
                  parts=['a round docking hatch with a small yellow submarine attached', 'a glass greenhouse dome full of green plants and red tomatoes', 'a cosy round library room full of notebooks seen through a big window', 'a small round galley with a stove, pots and a table for six', 'a big round panorama window with glowing fish outside', 'a cosy corner with two armchairs, a teapot and a red scarf on the table'],
                  ftheme='personal finds from a hidden deep sea research station', finds=['a small glass measuring beaker', 'a handwritten diary page, without readable writing', 'a ball of red yarn with knitting needles', 'a little blue teapot', 'a small wooden box with a shell collection', 'an old photo album with a ribbon', 'a long red knitted scarf', 'an old brass compass engraved with two little stars'])),
]


def main() -> None:
    p = ROOT / 'source.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    ids = {r['id'] for r in d['regions']}
    task_ids = {t['id'] for r in d['regions'] for t in r['tasks']}
    for n, c in enumerate(CAMPS):
        if c['id'] in ids:
            continue
        base = 72 + n
        tasks = []
        for i, (tid, title) in enumerate(c['tasks']):
            assert tid not in task_ids, tid
            x, y, w = POS[i]
            tasks.append({'id': tid, 'title': title, 'cost': base + 6 * i, 'x': x, 'y': y, 'w': w})
        cid, ctitle, color, items = c['chain']
        d['regions'].append({'id': c['id'], 'title': c['title'], 'intro': c['intro'], 'outro': c['outro'], 'chains': CH + [cid], 'tasks': tasks, 'artifact': cid, 'museum': c['museum'], 'minApp': '0.20.0', 'season': 2})
        d['chains'].append({'id': cid, 'title': ctitle, 'color': color, 'items': [{'name': a, 'icon': b} for a, b in items]})
        for k, lines in c['story'].items():
            d['story'][f"start:{c['id']}" if k == 'start' else k] = [{'who': w, 'text': t} for w, t in lines]
        d['story'][f"visit:{c['id']}"] = [{'who': c['visit'][0], 'text': c['visit'][1]}]
    d['people'] = {'viktor': 'Viktor', 'helene': 'Helene'}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')
    prompts(CAMPS)
    print(len(d['regions']), 'Camps')


def prompts(camps) -> None:
    out = ['# Bilder: Season 2 „Unter dem Meer“ (Basecamp)', '', 'Pro Camp vier Bilder wie in Season 1. Dazu zwei Porträts (Viktor, Helene).', '']
    out += ['## Porträts', '', 'Viktor (people/viktor.png)', '```', 'A friendly portrait bust for a cosy hand-painted casual mobile game, matching existing round character portraits: Viktor Krall, a tall man in his fifties with a grey stubble beard and short grey hair, a dark leather jacket with a small golden eagle emblem, smiling a little sheepishly, seen from the chest up, facing the viewer. Soft painterly game art with clean shapes, gentle cel shading, warm light. Plain flat solid background in pure bright magenta (#ff00ff), a colour that appears nowhere in the objects, no gradient, no shadow. No text, no letters, no border, no frame. Square format 1:1.', '```', '', 'Helene (people/helene.png)', '```', 'A friendly portrait bust for a cosy hand-painted casual mobile game, matching existing round character portraits: Helene, a lively woman in her sixties with silver hair in a loose bun, kind eyes with laugh lines, a weathered blue research jacket and a long red knitted scarf, smiling warmly, seen from the chest up, facing the viewer. Soft painterly game art with clean shapes, gentle cel shading, warm light. Plain flat solid background in pure bright magenta (#ff00ff), a colour that appears nowhere in the objects, no gradient, no shadow. No text, no letters, no border, no frame. Square format 1:1.', '```', '']
    for c in camps:
        i = c['img']
        p = i['parts']
        f = i['finds']
        out += [f"## {c['title']} ({c['id']})", '', '1. Lagerszene – camp.jpg', '```',
                f"A cosy hand-painted illustration for a casual mobile merge game about a modern expedition, portrait format 2:3, showing {i['scene']}. The open ground in the lower two thirds is empty and flat so that buildings can be placed there later: no tents, no buildings, no vehicles, no people. Seen from slightly above like a stage set. Soft painterly game art with clean shapes, gentle cel shading, palette of {i['pal']}. No text, no letters, no logo, no signs, no border, no frame.", '```', '',
                '2. Spielbrett – board.jpg', '```',
                f"A seamless-looking background texture for the game board of a casual mobile merge game, portrait format 2:3, showing {i['board']}. Calm and even with low contrast so that game pieces stay clearly visible on top, no large objects, no paths, no people. Soft painterly game art with gentle shading, palette of {i['pal']}. No text, no letters, no logo, no border, no frame.", '```', '',
                '3. Bauteile (6 Stück)', '```',
                f"A sprite sheet for a cosy hand-painted casual mobile merge game about a modern expedition, matching a camp in this setting: {i['scene'].split(',')[0]}. Six separate objects arranged in a neat grid of 2 rows and 3 columns with generous empty space between them, every object complete and not touching any other or the edge. Top row from left to right: {p[0]}; {p[1]}; {p[2]}. Bottom row from left to right: {p[3]}; {p[4]}; {p[5]}. Each object seen from the front and slightly above. Soft painterly game art with clean shapes, gentle cel shading, warm light from the upper left, palette of {i['pal']}. Plain flat solid background in pure bright magenta (#ff00ff), a colour that appears nowhere in the objects, no gradient, no shadows, no floor, no people. No text, no letters, no numbers, no labels, no grid lines, no border, no frame. Landscape format 3:2.", '```', '',
                '4. Funde (8 Stufen)', '```',
                f"A sprite sheet for a cosy hand-painted casual mobile merge game about a modern expedition, showing eight {i['ftheme']} as one merge chain from a small simple find to a precious masterpiece. Eight separate objects arranged in a neat grid of 2 rows and 4 columns with generous empty space between them, every object complete, centred in its cell and not touching any other or the edge. Top row from left to right: {f[0]}; {f[1]}; {f[2]}; {f[3]}. Bottom row from left to right: {f[4]}; {f[5]}; {f[6]}; {f[7]}. Each object is a single clear game item icon seen from the front, bold readable shapes, the later items look increasingly precious and detailed. Soft painterly game art with clean shapes, gentle cel shading, warm light from the upper left. Plain flat solid background in pure bright magenta (#ff00ff), a colour that appears nowhere in the objects, no gradient, no shadows, no floor, no people. No text, no letters, no numbers, no labels, no grid lines, no border, no frame. Landscape format 2:1.", '```', '']
    (ROOT / 'BILDER_SEASON2.md').write_text('\n'.join(out), encoding='utf-8')


if __name__ == '__main__':
    main()
