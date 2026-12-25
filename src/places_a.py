# name|lat|lon|kind|gloss|regex (default: the name). Kinds: T town or port, P people, W water, M land or mountain, E event site
G={}
G['eighty-days']='''
Saville Row|51.511|-0.140|T|Fogg's house at No. 7, where the clocks are never wrong
Reform Club|51.507|-0.133|T|The London club where the wager is made and won
Charing Cross|51.508|-0.125|T|The station where the journey begins|Charing Cross
Paris|48.86|2.35|T|Crossed by train on the first morning
Mont Cenis|45.26|6.90|M|The new Alpine railway route into Italy
Brindisi|40.64|17.95|T|Port where the Mongolia is boarded
Suez|29.97|32.55|T|Where Fix begins his pursuit
Red Sea|20|38.5|W|A rough passage in the Mongolia
Mocha|13.32|43.25|T|Coffee port in Yemen, seen from the deck
Bab-el-Mandeb|12.6|43.3|W|The strait at the foot of the Red Sea|Bab.el.Mande[bl]
Aden|12.79|45.02|T|Coaling station, reached ahead of time
Indian Ocean|9|63|W|Crossed quickly with a fair wind
Bombay|18.94|72.83|T|Where the railway across India begins
Malabar Hill|18.95|72.80|M|Site of the pagoda where Passepartout loses his shoes
Elephanta|18.96|72.93|M|Island caves near Bombay|Elephanta
Burhampoor|21.31|76.23|T|Modern Burhanpur, a stop for new slippers
Vindhias|22.8|78.5|M|The Vindhya hills, crossed by elephant
Bundelcund|24.6|80.0|M|Bundelkhand, the forest country of Aouda's rescue
Kholby|24.5|80.6|T|The village where the railway line stops. Verne's invention, placed about here|Kholby
Pillaji|24.7|80.8|E|The temple where Aouda is saved from the pyre. Verne's invention, placed about here|Pillaji
Allahabad|25.44|81.85|T|Where the railway resumes. Now Prayagraj
Benares|25.32|82.99|T|Varanasi, where Sir Francis leaves the train
Monghir|25.37|86.47|T|Munger, compared here to an English factory town
Chandernagor|22.87|88.37|T|The French enclave on the Hooghly
Ganges|25.6|84.2|W|Followed by the train through Bengal
Calcutta|22.57|88.36|T|Where Fogg and Passepartout are tried and bailed
Andaman|12|92.8|M|Islands passed aboard the Rangoon
Singapore|1.29|103.85|T|A short stop for coal and a carriage drive
Hong Kong|22.28|114.16|T|Where Fix drugs Passepartout to delay Fogg
Macao|22.19|113.54|T|Portuguese port near Hong Kong
Canton|23.13|113.26|T|Named for its river, by Hong Kong
Formosa|23.8|121|M|Taiwan, passed by the Tankadere in a storm|Formosa|Fo.?Kien
Shanghai|31.23|121.47|T|Where the pilot boat catches the American steamer
Nagasaki|32.75|129.87|T|Considered as a way to reach the steamer
Yokohama|35.44|139.64|T|Where Passepartout joins the Long Noses
Pacific|38|-170|W|Crossed on the General Grant
San Francisco|37.77|-122.42|T|Caught up in a political riot
Sacramento|38.58|-121.49|T|Passed at midnight|Sacramento
Sierra Nevada|39.3|-120.4|M|Climbed by the railway
Reno|39.53|-119.81|T|A breakfast stop
Great Salt Lake|41.1|-112.5|W|Skirted by the train
Salt Lake City|40.76|-111.89|T|Toured in two hours
Ogden|41.22|-111.97|T|Junction for Salt Lake City
Medicine Bow|41.90|-106.20|E|The train leaps a failing bridge at full speed|Medicine Bow
Fort Kearney|40.64|-99.0|E|Soldiers here stop the runaway train|Fort Kearney
Platte River|40.9|-98.4|W|Followed across Nebraska
Sioux|41|-101.5|P|Attack the train on the plains
Omaha|41.26|-95.94|T|Reached by sledge under sail
Chicago|41.88|-87.63|T|Already rebuilt after the great fire
New York|40.71|-74.01|T|The China has sailed 45 minutes before
Hudson|40.75|-74.02|W|Where Fogg finds the Henrietta
Bordeaux|44.84|-0.58|T|Where the Henrietta was meant to go
Queenstown|51.85|-8.29|T|Now Cobh in Ireland, where Fogg lands
Dublin|53.35|-6.26|T|Crossed by express train
Liverpool|53.41|-2.99|T|Where Fix finally makes his arrest
'''
G['odyssey']='''
Troy|39.957|26.239|T|The ruined city Ulysses sails from|Troy|Ilium
Tenedos|39.82|26.04|M|Island where the homeward fleet quarrels
Ciconians|40.88|25.5|P|Raided at Ismarus, they strike back|Cicon|Ismarus
Maleia|36.44|23.20|M|The cape where storms drive ships off course|Mal[eé]a|Maleia
Cythera|36.25|23.0|M|Island passed as the wind takes them
Lotus-eaters|33.8|10.9|P|Their fruit makes men forget home. Traditionally Djerba|Lotus|lotus
Cyclops|37.56|15.17|P|Polyphemus and his kin. Traditionally by Etna|Cyclops
Aeolus|38.5|14.95|M|Keeper of the winds. Traditionally the Aeolian Islands|Aeolus|Aeolia
Laestrygonians|41.39|9.16|P|Giants who sink the fleet. Often placed at Bonifacio|[Ss]trigon|strygon|L.strig
Circe's isle|41.23|13.05|M|Aeaea. Traditionally Monte Circeo|Circ[eè]|Aeaea
Cimmerians|40.84|14.05|P|A people in endless mist by the land of the dead. Traditionally near Avernus|Cimmeri
Sirens|40.58|14.43|E|Their song wrecks ships. Traditionally Li Galli|Sirens
Scylla|38.25|15.72|E|Six-headed terror of the strait. Traditionally Messina|Scylla
Charybdis|38.26|15.63|E|The whirlpool opposite|Charybdis
Isle of the Sun|37.8|15.0|M|Thrinacia, where the cattle are eaten. Traditionally Sicily|Thrinac|Trinacr
Ogygia|36.05|14.25|M|Calypso's island. Traditionally Gozo|Ogygia
Scheria|39.62|19.9|T|Home of the Phaeacians. Traditionally Corfu|Scheria|Phaeacia
Ithaca|38.37|20.72|T|Home
Neritus|38.44|20.66|M|The wooded mountain of Ithaca|Neritus
Samos|38.2|20.6|M|Kefalonia in Homer's list, beside Ithaca|Sam[eé]\\b|Samos
Asteris|38.41|20.6|M|Islet where the suitors lie in ambush|Asteris
Dulichium|38.33|21.1|M|A rich island that sends 52 suitors. Its place is unknown|Dulichium
Zacynthus|37.79|20.8|M|Zakynthos|Zacynthus
Taphos|38.65|20.75|M|Island of Mentes|Taphos|Taphian
Thesprotians|39.5|20.4|P|People of the mainland to the north|Thesproti
Dodona|39.55|20.79|T|Oracle of Jove in an oak|Dodona
Pylos|37.03|21.69|T|Nestor's palace on the sandy shore|Pylos
Pherae|37.04|22.11|T|A night's halt on the road to Sparta|Pherae
Sparta|37.07|22.43|T|Palace of Menelaus and Helen|Sparta|Lacedaemon
Mycenae|37.73|22.76|T|City of the murdered Agamemnon|Mycen
Argos|37.63|22.72|T|Land of the Argives|Argos
Elis|37.89|21.38|T|Horse country across the water|Elis
Athens|37.97|23.73|T|Passed by Menelaus on his way home|Athens
Sunium|37.65|24.02|M|Cape Sounion, where Menelaus's pilot dies|Sunium
Delphi|38.48|22.5|T|Seat of Apollo's oracle|Delph|Pytho
Parnassus|38.53|22.62|M|Where the boar gave Ulysses his scar|Parnass
Olympus|40.09|22.36|M|Home of the gods|Olymp
Crete|35.3|25|M|Island of ninety cities, used in Ulysses's false tales|Crete|Cretan
Lemnos|39.9|25.25|M|Vulcan's favourite island|Lemnos
Lesbos|39.2|26.3|M|Stop on the voyage home from Troy|Lesbos
Chios|38.4|26.0|M|Passed on the way across the Aegean|Chios
Delos|37.4|25.27|M|Where Ulysses saw the young palm|Delos
Pharos|31.21|29.89|M|Island off Egypt where Menelaus wrestles Proteus|Pharos
Egypt|30.5|31|M|Where Menelaus wandered and grew rich|Egypt
Thebes in Egypt|25.72|32.61|T|Its wealth fills Helen's house|Egyptian Thebes|Thebes, .{0,30}Egypt
Sidon|33.56|35.37|T|City of craftsmen in silver|Sidon
Phoenicians|33.9|35.5|P|Sailors, traders and kidnappers|Phoenici
Cyprus|35|33|M|Visited by Menelaus, and home of Venus|Cyprus
Ethiopians|17|36|P|Neptune's distant hosts at the start of the poem|[AE]+thiop
'''
G['south']='''
Buenos Aires|-34.6|-58.37|T|Last city before the ice
Grytviken|-54.28|-36.51|T|Whaling station where the captains warn of heavy ice|Gr[yi]tviken|Grytviken
South Georgia|-54.4|-36.7|M|First base and last refuge
South Sandwich Group|-57.8|-26.5|M|Passed in the first belt of pack ice|South Sandwich
Coats Land|-76|-25|M|The ice coast that Endurance followed south|Coats.{0,2} Land
Caird Coast|-76|-24.5|M|New land named for a backer of the expedition|Caird Coast
Vahsel Bay|-77.8|-34.7|T|The landing place that was never reached|Vahsel Bay
Weddell Sea|-73|-45|W|Where the ship is caught and carried for ten months
Ocean Camp|-68.7|-52.3|E|Camp on the floe after the ship is lost. (Position approximate)
Patience Camp|-67|-54|E|Drifting home for more than three months. (Position approximate)
Paulet Island|-63.58|-55.78|M|Had a hut and stores, but could not be reached|Paulet Island
Graham Land|-65|-61|M|The peninsula to the west of the drift
Deception Island|-62.97|-60.65|M|A possible refuge used by whalers
Joinville|-63.25|-55.7|M|Island at the tip of the peninsula|Joinville
Clarence Island|-61.2|-54.05|M|Its peak is the first land sighted in the boats
Elephant Island|-61.13|-55.1|E|Twenty-two men wait here under two upturned boats
Cape Wild|-61.1|-54.87|E|The camp on Elephant Island|Cape Wild|Point Wild
Cape Horn|-55.98|-67.27|M|Seas of this latitude nearly sink the James Caird|Cape Horn|the Horn
King Haakon Bay|-54.15|-37.3|E|The James Caird reaches South Georgia
Peggotty Camp|-54.14|-37.2|E|Start of the walk across the mountains|Peggotty Camp
Possession Bay|-54.1|-37.1|W|Seen by mistake as the way ahead|Possession Bay
Husvik|-54.18|-36.7|T|Whaling station named in the crossing
Stromness|-54.16|-36.71|T|Where three ragged men walk in from the mountains
Falkland Islands|-51.7|-59|M|Base for a failed rescue|Falkland
Port Stanley|-51.69|-57.85|T|Where Shackleton searched for a ship
Punta Arenas|-53.16|-70.91|T|Where the Yelcho was found
Ross Sea|-75|-175|W|The far side, where the second party worked
Cape Evans|-77.64|166.4|T|Hut of the Ross Sea party
Hut Point|-77.85|166.64|T|Shelter at the edge of the ice shelf
Cape Royds|-77.55|166.17|T|Hut from Shackleton's 1907 expedition
Glacier Tongue|-77.7|166.8|M|Ice tongue in McMurdo Sound
Erebus|-77.53|167.17|M|The volcano above the huts
McMurdo Sound|-77.5|165|W|Where the Aurora was torn from her moorings|McMurdo|M.Murdo
Cape Crozier|-77.52|169.4|M|East end of Ross Island
Barrier|-80|175|M|The great ice shelf the depot party crossed|the Barrier|Ice Barrier
Minna Bluff|-78.52|166.4|M|Site of a vital depot|Minna Bluff|the Bluff
Beardmore Glacier|-83.7|171|M|The planned route from the Pole
Mount Hope|-83.5|171.27|E|The last depot, laid for men who never came
Cape Adare|-71.3|170.2|M|Passed by the drifting Aurora
Mount Melbourne|-74.35|164.7|M|Seen during the Aurora's drift
Macquarie Island|-54.6|158.9|M|Wireless station beyond the Aurora's range
New Zealand|-45|169|M|Base of the relief of the Ross Sea party
Port Chalmers|-45.82|170.62|T|Where the damaged Aurora arrived
'''
G['mungo-park']='''
Jillifrey|13.34|-16.38|T|Juffure, his landing place on the Gambia|Jillifre[ey]
Vintain|13.2|-16.0|T|A trading creek south of the river|Vintain
Jonkakonda|13.55|-14.77|T|A river port near Pisania. (Position approximate)|Jonkakonda
Pisania|13.5|-14.8|T|Dr Laidley's trading post, his base. (Position approximate)
Gambia|13.45|-15.5|W|The river he followed inland|Gambia
Feloops|12.9|-16.4|P|The Jola of the coast|Feloop
Jaloffs|14.7|-15.5|P|The Wolof|Jalof|Jaloff
Foulahs|14|-12.8|P|The Fulani|Foulah
Mandingoes|13|-10|P|The Mandinka, his hosts and guides|Mandingo
Serawoollies|14.6|-11.5|P|The Soninke, known as traders|Serawooll
Moors|15.8|-9|P|The desert rulers who held him captive|Moors
Woolli|13.7|-13.8|M|The kingdom of Wuli|Woolli|Walli\\b
Medina|13.6|-13.6|T|Wuli's capital. The king begs him to turn back. (Position approximate)|Medina
Kolor|13.7|-13.3|T|Where he sees the costume of Mumbo Jumbo. (Position approximate)|Kolor
Tallika|13.9|-12.6|T|Frontier town of Bondou. (Position approximate)|Tallika
Bondou|14.2|-12.4|M|Kingdom whose ruler takes his best blue coat|Bondou
Fatteconda|14.4|-12.3|T|Bondou's royal town. (Position approximate)|Fatteconda
Falemé|14.3|-12.2|W|River crossed on the way east|Falem
Joag|14.7|-11.8|T|Frontier town of Kajaaga, where half his goods are taken. (Position approximate)|Joag
Kajaaga|14.7|-12.2|M|The Soninke kingdom of Galam|Kajaaga|Gallam
Kayee|14.45|-11.44|T|Kayes, where he crosses the Senegal|Kayee
Senegal|14.7|-12.4|W|Crossed at Kayee with horses swimming|Senegal
Teesee|14.2|-11.0|T|Tisi, ruled by a chief who searches his bags. (Position approximate)|Teesee
Kasson|14.3|-10.9|M|Khasso, a kingdom at war|Kasson
Kooniakary|14.57|-10.9|T|Koniakary, capital of Kasson|Kooniakary
Kemmoo|14.9|-9.9|T|Seat of the king of Kaarta. (Position approximate)|Kemmoo
Kaarta|14.8|-10|M|Bambara kingdom at war with Bambarra|Kaarta
Jarra|15.1|-9.2|T|The town where his party breaks up. (Position approximate)|Jarra
Ludamar|15.7|-9|M|The Moorish kingdom of Ali|Ludamar
Benowm|15.5|-8.8|E|Ali's camp, where he is a prisoner. (Position approximate)|Benowm
Deena|15.1|-7.6|T|Robbed and insulted here. (Position approximate)|Deena
Bubaker|15.9|-8.6|E|Camp where he makes his escape plans. (Position approximate)|Bubaker
Queira|15.2|-9|E|He slips away from here at daybreak. (Position approximate)|Queira
Wawra|14.6|-8|T|First Bambarra town after the escape. (Position approximate)|Wawra
Sego|13.43|-6.27|T|Segou, where he first sees the Niger|Sego\\b
Niger|13.7|-5.8|W|The goal of the journey, flowing east|Niger|Joliba
Bambarra|13.2|-6.6|M|Kingdom of Mansong|Bambarra
Sansanding|13.73|-6|T|Busy market town on the river|Sansanding
Silla|13.97|-5.5|T|The farthest point of the first journey. (Position approximate)|Silla
Jenné|13.9|-4.55|T|A great town he hears of but does not reach|Jenn[eé]
Timbuctoo|16.77|-3.01|T|Described to him by travellers|Timbuctoo
Houssa|12|8.5|M|Hausaland, rumoured to be greater than Timbuctoo|Houssa
Yamina|13.3|-7.2|T|Nyamina, on the way back upstream|Yamina
Bammakoo|12.65|-8|T|Bamako, smaller than he expected|Bammakoo
Sibidooloo|12.4|-8.4|T|Reached after bandits strip him. (Position approximate)|Sibidooloo
Wonda|12.3|-8.7|T|Fever and famine. (Position approximate)|Wonda
Kamalia|12.1|-8.8|T|Karfa Taura shelters him for seven months. (Position approximate)|Kamalia
Manding|12|-8.6|M|The homeland of the Mandingoes|Manding\\b
Kinytakooro|12.0|-9.3|T|Last stop before the wilderness. (Position approximate)|Kinytakooro
Jallonka wilderness|12.1|-10.3|M|Crossed in five days of forced marches with a slave caravan|Jallonka
Malacotta|13|-11.8|T|Friendly halt on the return. (Position approximate)|Malacotta
Bambouk|13.6|-11.4|M|Gold country between the rivers|Bambouk
Goree|14.67|-17.4|T|The island where his slave ship lay before crossing|Goree
Antigua|17.1|-61.8|T|He reaches home by way of the West Indies|Antigua
'''
