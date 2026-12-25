# name|lat|lon|kind|note   kind: C major city, T town, S salt, G gold, P people, K kingdom, L land, M mountain, W water, I island
RAW='''
Timbuktu|16.77|-3.01|C|Caravan city where desert and river met. It grew from a Tuareg camp into the best known market and seat of learning in the western Sudan.
Djenne|13.9|-4.55|C|Merchant town in the floodlands of the Bani, the river partner of Timbuktu and an outlet for gold and kola from the south.
Gao|16.27|-0.05|C|Capital of Songhai on the Niger bend, known to Arabic writers as Kawkaw. It fell to the Moroccans in 1591.
Walata|17.3|-7.03|C|Southern end of the desert crossing from Taghaza. Ibn Battuta arrived here in 1352.
Kumbi Saleh|15.77|-7.97|C|Ruins widely identified with the capital of ancient Ghana, described by al-Bakri as twin towns, one royal and one Muslim.
Awdaghust|17.42|-10.4|C|Oasis market of the Sanhaja, contested by Ghana and taken by the Almoravids about 1054. Usually identified with Tegdaoust.
Niani|11.38|-8.38|C|Often proposed as the capital of Mali. Its location remains disputed. (Position uncertain)
Sijilmasa|31.28|-4.28|C|The great northern gate of the gold trade, in the Tafilalt oasis. Founded in the 8th century, now ruins by Rissani.
Marrakech|31.63|-7.99|C|Founded by the Almoravids about 1070. Ahmad al-Mansur launched the invasion of Songhai from here.
Fez|34.05|-4.98|C|Marinid capital, city of scholars and merchants, and the home in youth of Leo Africanus.
Tlemcen|34.88|-1.32|C|Zayyanid capital and gold market. The Maqqari brothers ran a trading house from here to Walata.
Tunis|36.8|10.17|C|Hafsid capital and a chief Mediterranean outlet for Saharan goods.
Tripoli|32.89|13.19|C|Head of the roads to Ghadames, the Fezzan and Bornu, and a base for later European explorers.
Cairo|30.04|31.24|C|Mansa Musa's stay on pilgrimage in 1324 released so much gold that its price in the city fell.
Kano|12.0|8.52|C|Hausa city famed for cloth and leather, later the leading market of the central Sudan.
Agades|16.97|7.99|C|Tuareg sultanate of Air on the road between Hausaland and the Fezzan.
Katsina|12.99|7.6|T|Hausa city and southern terminus for caravans through Air.
Ghadames|30.13|9.5|C|Oasis whose merchants traded across the whole desert, the Roman Cydamus.
Ghat|24.96|10.18|T|Tuareg market town between Ghadames, the Fezzan and Air.
Murzuk|25.92|13.92|C|Chief town of the Fezzan in later centuries and a hub of the Bornu road.
Zawila|26.17|15.12|T|Early capital of the Fezzan and an entrepot of the slave trade.
Germa|26.54|13.06|T|Ancient Garama, capital of the ancient Garamantes.
Awjila|29.11|21.29|T|Oasis known to Herodotus, a stage on the road from Egypt to the Fezzan.
Siwa|29.2|25.52|T|Oasis of the oracle of Ammon, on the caravan road to Cairo.
Kufra|24.18|23.29|T|Remote oases in the Libyan Desert, on the 19th century road to Wadai.
Wargla|31.95|5.33|T|Ibadi trading oasis with old links to Tadmekka and the Sudan.
Tuggurt|33.1|6.06|T|Oasis town of the Wadi Righ, north of Wargla.
Tamentit|27.77|-0.26|T|Principal old town of Tuat, once home to a notable Jewish community.
In Salah|27.2|2.48|T|Market of the Tidikelt oases and a rendezvous for desert caravans.
Gurara|29.26|0.23|T|Group of oases around Timimoun, at the north of the Tuat chain.
Figuig|32.11|-1.23|T|Oasis on the road between Tlemcen and the Tafilalt.
Tahert|35.4|1.33|T|Capital of the Rustamid Ibadi state, whose merchants were early in the Sudan trade.
Taroudant|30.47|-8.88|T|Chief town of the Sus.
Nul Lamta|28.99|-10.06|T|Early desert port of the Wadi Nun, known for Lamta shields.
Tamdult|29.55|-8.2|T|Medieval mining and caravan town, starting point of a road to Awdaghust. (Position approximate)
Aghmat|31.42|-7.8|T|Early Almoravid base before Marrakech was founded.
Meknes|33.89|-5.55|T|Imperial city of Mulay Ismail.
Rabat and Salee|34.03|-6.83|T|Atlantic river port, later notorious for its corsairs.
Ceuta|35.89|-5.31|T|Taken by Portugal in 1415, an opening step toward Atlantic exploration.
Tangier|35.77|-5.8|T|Strait port and birthplace of Ibn Battuta.
Melilla|35.29|-2.94|T|Mediterranean outlet, Spanish from 1497.
Honein|35.18|-1.65|T|Medieval harbour of Tlemcen.
Oran|35.7|-0.64|T|Port of Tlemcen, taken by Spain in 1509.
Algiers|36.77|3.06|T|Corsair capital under Ottoman rule.
Bougie|36.75|5.06|T|Port of Bejaia, trading with Genoa, Pisa and Catalonia.
Bone|36.9|7.76|T|Ancient Hippo, now Annaba, a port for European merchants.
Kairouan|35.68|10.1|T|Founded about 670, the first great Arab city of the Maghreb.
Mahdia|35.5|11.06|T|Fatimid capital and port.
Gabes|33.88|10.1|T|Coastal oasis linking Tunisia with the desert.
Djerba|33.8|10.85|I|Island community of Ibadi merchants.
Carthage|36.85|10.33|T|Punic metropolis, whose sailors knew of silent gold barter on the Atlantic coast.
Leptis Magna|32.64|14.29|T|Roman city of Tripolitania.
Cyrene|32.82|21.86|T|Greek colony of Cyrenaica.
Benghazi|32.12|20.07|T|Coastal end of the later road through Kufra to Wadai.
Alexandria|31.2|29.92|T|Port of Egypt's Mediterranean trade.
Asyut|27.18|31.18|T|Nile end of the Forty Days Road from Darfur.
Aswan|24.09|32.9|T|Frontier town at the First Cataract.
Dongola|18.22|30.74|T|Old Dongola, capital of the Nubian kingdom of Makuria.
Meroe|16.94|33.75|T|Ancient capital of Kush.
Kobbei|13.95|25.1|T|Merchant town of Darfur, start of the Forty Days Road. (Position approximate)
Wara|14.23|20.7|T|Old capital of Wadai.
Arawan|18.9|-3.53|T|Well station and last great halt before Timbuktu.
Taodeni|22.67|-3.98|S|Salt mine that replaced Taghaza at the end of the 16th century.
Taghaza|23.6|-5.0|S|Salt mines where, Ibn Battuta wrote, even houses were built of salt slabs. Songhai and Morocco fought over them.
Idjil|22.67|-12.55|S|Sebkha supplying bar salt to the western Sudan.
Awlil|18.1|-16.0|S|Early coastal salt workings described by Arabic geographers. (Position approximate)
Bilma|18.69|12.92|S|Salt oasis of Kawar, supplied by the great Tuareg salt caravans.
Tegidda|17.43|6.58|S|Salt springs west of Air, near medieval Takedda.
Takedda|17.75|6.95|T|Copper town visited by Ibn Battuta in 1353, usually identified with Azelik.
Tadmekka|18.78|1.18|T|Berber trading town identified with Es Souk, linking Gao with Wargla and Ghadames.
Wadan|20.93|-11.62|T|Oasis of the Adrar, where the Portuguese attempted a trading post in the 15th century.
Shinqit|20.46|-12.37|T|Chinguetti, gathering place of pilgrims and scholars.
Azugi|20.55|-13.1|T|Almoravid stronghold in the Adrar.
Tishit|18.44|-9.5|T|Oasis on the salt road from Idjil.
Nema|16.62|-7.26|T|Later caravan town south of Walata.
Arguin|20.6|-16.45|I|Island trading post built by the Portuguese in the 1440s to divert the desert trade to the sea.
Takrur|16.6|-14.9|K|Early Muslim state on the Senegal, whose name was later applied to West African Muslims at large.
Silla|14.9|-12.4|T|Town on the Senegal in al-Bakri's account. (Position uncertain)
Kabara|16.68|-3.0|T|River port of Timbuktu.
Tondibi|16.65|-0.25|T|Battlefield where Judar Pasha's musketeers broke the Songhai army in March 1591.
Kukiya|15.2|0.75|T|Early seat of the Songhai rulers, downstream from Gao, at or near Bentia.
Tirekka|16.9|-1.8|T|Early market on the Niger bend. (Position uncertain)
Hombori|15.28|-1.7|T|Town beneath the great cliffs inside the Niger bend.
Segu|13.43|-6.27|T|Bambara capital, where Mungo Park first saw the Niger in 1796.
Sansanding|13.73|-6.0|T|Niger market where Park prepared for his final voyage.
Nioro|15.23|-9.59|T|Principal town of Kaarta.
Diara|15.45|-9.3|T|Town of the Diawara kingdom, a successor of Ghana. (Position approximate)
Kangaba|11.94|-8.42|T|Mandinka chieftaincy linked with the rise and survival of Mali.
Bamako|12.65|-8.0|T|Niger town reached by Park on his second journey.
Kong|9.15|-4.61|T|Dyula trading town on the kola and gold roads.
Begho|7.85|-2.48|T|Dyula market on the edge of the Akan forest.
Salaga|8.55|-0.52|T|Great kola market of Gonja.
Bobo Dioulasso|11.18|-4.29|T|Dyula settlement on the road from Djenne to the south.
Wagadugu|12.37|-1.53|T|Seat of the Mossi ruler, the Mogho Naba.
Kumasi|6.69|-1.62|T|Capital of Ashanti.
Elmina|5.08|-1.35|T|Portuguese castle of 1482, drawing gold south to the coast.
Benin|6.34|5.62|T|Forest kingdom in contact with the Portuguese from the 1480s.
Say|13.1|2.37|T|Crossing place on the middle Niger.
Bussa|10.2|4.58|T|Rapids where Mungo Park died in 1806.
Sokoto|13.06|5.24|C|Capital of the caliphate founded by Usuman dan Fodio.
Gobir|13.7|6.7|K|Hausa state where Usuman dan Fodio began his movement.
Kebbi|12.6|4.3|K|State of the Kanta, which threw off Songhai rule in the 16th century.
Zaria|11.08|7.72|T|Hausa city of Zazzau.
Daura|13.04|8.32|T|Town honoured in legend as the mother of the Hausa states.
Zinder|13.8|8.99|T|Later caravan town on the road to Air.
Assode|18.45|8.45|T|Old Tuareg town in the Air mountains.
Gazargamu|13.05|12.3|T|Capital of Bornu from the later 15th century.
Kukawa|12.92|13.57|T|Capital of 19th century Bornu, visited by Denham, Clapperton and Barth.
Njimi|14.2|16.0|T|Old capital of Kanem. (Position uncertain)
Venice|45.44|12.33|T|Merchant republic with regular galley trade to the Barbary ports.
Genoa|44.41|8.93|T|Home of the merchant Malfante, who wrote from Tuat in 1447.
Majorca|39.6|2.9|I|Home of the Jewish mapmakers behind the Catalan Atlas of 1375.
Barcelona|41.39|2.17|T|Catalan port active in the Barbary trade.
Pisa|43.72|10.4|T|Early trading partner of the Maghreb.
Marseilles|43.3|5.37|T|Port with old commerce in Barbary.
Lisbon|38.72|-9.14|C|Point of departure for the Portuguese voyages down the African coast.
Seville|37.39|-5.98|T|Almohad and later Castilian city, receiver of African gold.
Cordoba|37.88|-4.78|T|Capital of the western caliphate, whose rulers minted gold dinars.
Granada|37.18|-3.6|T|Last Muslim kingdom of Spain, which fell in 1492. Birthplace of Leo Africanus and home of the poet as-Sahili.
Almeria|36.84|-2.46|T|Port of Moorish Spain.
Palermo|38.12|13.36|T|Sicilian court where al-Idrisi compiled his geography.
Bambuk|13.6|-11.4|G|Gold country between the Senegal and Faleme, the likely heart of the older Wangara trade.
Bure|11.9|-9.9|G|Goldfield on the upper Niger that enriched Mali.
Lobi|10.0|-3.1|G|Goldfield near the Black Volta.
Akan goldfields|6.2|-2.6|G|Forest gold that fed Begho and later the European forts.
Ghana|15.0|-9.1|K|The first of the great Sudanese empires, the Land of Gold of the Arabic writers.
Mali|12.9|-6.9|K|Empire of Sundiata and Mansa Musa, dominant in the 14th century.
Songhai|15.0|-1.0|K|Empire of Sonni Ali and the Askias, overthrown by Morocco in 1591.
Kanem|14.6|15.0|K|Kingdom northeast of Lake Chad, ancestor of Bornu.
Bornu|12.2|12.4|K|Long lived state west of Lake Chad.
Hausaland|12.4|8.1|K|Cluster of walled city states between the Niger and Bornu.
Morocco|32.7|-6.4|K|Realm of Almoravids, Almohads, Marinids and Sadians.
Ifriqiya|35.3|8.8|K|Medieval name for Tunisia and its borders.
Egypt|28.3|30.0|K|Mamluk power that received the pilgrim kings of the Sudan.
Nubia|20.0|31.8|K|Christian kingdoms of the middle Nile until the late Middle Ages.
Darfur|13.0|24.3|K|Sultanate at the head of the Forty Days Road.
Wadai|13.2|20.8|K|Sultanate east of Lake Chad.
Kaarta|14.6|-10.2|K|Bambara kingdom visited by Park.
Jolof|15.2|-15.8|K|Wolof state behind Cape Verde.
Soso|13.7|-7.8|K|Successor state of Ghana, defeated by Sundiata about 1235. (Position approximate)
Masina|14.8|-4.6|K|Fulani country in the inland delta of the Niger.
Mossi states|12.9|-1.6|K|Kingdoms inside the Niger bend that resisted both Mali and Songhai.
Gonja|9.0|-1.2|K|State controlling much of the northern kola trade.
Ashanti|6.9|-1.0|K|Forest power risen on gold.
Nupe|9.1|5.8|K|Kingdom on the lower Niger.
Yoruba|8.0|4.0|P|People of Oyo and Ife, west of the lower Niger.
Al-Andalus|38.2|-3.6|K|Moorish Spain, bound to the Maghreb by dynasty and trade.
Barbary|35.4|3.6|L|European name for the Berber lands of North Africa.
Sanhaja|21.3|-9.0|P|Veiled Berber confederation of the western desert, from whom the Almoravids sprang.
Lamtuna|19.7|-11.0|P|Leading Sanhaja tribe of the Almoravid movement.
Gudala|19.2|-15.0|P|Sanhaja of the Atlantic side, among the first hearers of Ibn Yasin.
Masufa|21.0|-5.6|P|Sanhaja who guided caravans and worked Taghaza in Ibn Battuta's day.
Lamta|28.0|-8.3|P|Berbers of the Wadi Nun, makers of prized oryx hide shields.
Zanata|34.0|1.0|P|Berber group behind the Marinids and Zayyanids.
Masmuda|30.9|-9.0|P|Settled Berbers of the High Atlas, founders of the Almohad movement.
Zenaga|18.2|-14.3|P|Berbers of Mauritania whose name survives, by many accounts, in Senegal.
Tuareg|21.0|3.0|P|Veiled Berber nomads who guided, taxed and raided the central Saharan caravans.
Ahaggar Tuareg|24.2|5.0|P|Tuareg of the Hoggar massif.
Azger|26.0|8.7|P|Tuareg of the Tassili, near Ghat.
Iwillimidden|16.6|3.0|P|Tuareg of the country east of the Niger bend.
Kel Air|18.1|9.6|P|Tuareg of the Air massif.
Garamantes|27.3|12.0|P|Ancient people of the Fezzan, described by Herodotus with their chariots.
Tebu|20.5|16.6|P|People of Tibesti and the eastern Sahara.
Beni Hassan|24.6|-12.8|P|Arab tribes who spread into the western Sahara from the late Middle Ages.
Beni Hilal|33.7|7.4|P|Arab nomads who entered Ifriqiya in the 11th century.
Beni Sulaim|30.7|17.6|P|Arab nomads associated with Cyrenaica and Tripolitania.
Nasamones|30.9|20.2|P|Libyan people whose desert journey is told by Herodotus.
Soninke|14.5|-8.2|P|Founders of Ghana, also called Sarakole.
Mandingo|12.2|-9.3|P|People of Mali, also called Mandinka or Malinke.
Wangara|12.7|-10.6|P|The Sudanese gold traders, and the Island of Gold al-Idrisi described: 300 miles by 150 and flooded yearly by the river. It has never been securely located. Bovill thought the account almost exactly fits Bure. Most historians read it as Bambuk and Bure. Susan McIntosh argued in 1981 for the inland Niger delta, a place where gold was traded, not mined.
Dyula|10.2|-5.6|P|Muslim merchants who carried trade toward the forest.
Bambara|13.0|-5.4|P|People of Segu and Kaarta.
Songhai people|15.9|0.9|P|River people of the Niger bend.
Sorko|14.0|1.4|P|Fishermen and boatmen of the Niger.
Fulani|14.4|-3.3|P|Cattle people spread from the Senegal to Lake Chad.
Tukulor|15.6|-13.4|P|Muslim people of the middle Senegal.
Wolof|14.7|-16.0|P|People of the coast between Senegal and Gambia.
Serer|14.0|-16.1|P|People south of Cape Verde.
Mossi|12.1|-0.4|P|Horsemen of the Volta headwaters.
Dogon|14.4|-2.6|P|Cliff dwellers of Bandiagara.
Hausa|11.6|9.2|P|Traders and craftsmen of the walled cities.
Kanuri|13.4|11.2|P|People of Bornu.
Kanembu|13.9|14.8|P|People of Kanem.
Bulala|13.0|18.0|P|Rivals who drove the Kanem rulers toward Bornu.
Akan|6.6|-3.3|P|Forest people of the gold country.
Mauretania|34.7|-3.6|L|Roman name for the land of the Moors in northwest Africa.
Tuat|27.0|-0.9|L|String of oases at the crossroads of the Sahara.
Tafilalt|30.9|-3.4|L|Oasis region of Sijilmasa.
Fezzan|27.6|14.9|L|Oasis country south of Tripoli.
Tripolitania|31.3|13.2|L|Hinterland of Tripoli.
Cyrenaica|31.7|23.0|L|Greek and later Arab land east of the Syrtis.
Sus|29.9|-9.0|L|Plain between the High and Anti Atlas.
Draa|29.9|-6.4|L|Valley where Moroccan armies gathered for the desert.
Adrar|20.0|-13.0|L|Rocky oasis country of Mauritania.
Hodh|16.6|-8.8|L|Sahel basin around Walata and Kumbi.
Azawad|19.6|-2.2|L|Plains north of Timbuktu.
Tanezrouft|24.3|-0.6|L|Waterless plain, one of the most feared crossings.
El Djouf|21.9|-7.2|L|Vast empty basin of the western Sahara.
Tenere|18.2|11.0|L|Sand desert between Air and Kawar.
Kawar|19.4|12.9|L|Oasis chain of the Bornu road.
Libyan Desert|25.8|26.2|L|The driest expanse of the Sahara.
Bilad as-Sudan|10.7|13.0|L|Land of the Blacks, the Arabic name for the belt south of the desert.
Guinea|7.4|-7.4|L|European name for the forest coast and its hinterland.
Gold Coast|4.6|-1.6|L|Shore of the European gold forts.
Rio de Oro|23.7|-15.0|L|Inlet named in the hope of a river of gold.
High Atlas|31.6|-6.3|M|Snowy wall between Marrakech and the desert.
Saharan Atlas|33.4|1.6|M|Range dividing the high plains from the desert.
Ahaggar|23.2|5.9|M|Volcanic highlands at the centre of the Sahara.
Tassili n Ajjer|25.6|7.6|M|Sandstone plateau famous for its rock paintings.
Adrar n Iforas|19.6|1.8|M|Hills around Tadmekka.
Air|18.6|8.6|M|Massif of Agades, also called Azbin.
Tibesti|21.0|17.6|M|Highest mountains of the Sahara.
Jebel Marra|13.0|24.2|M|Volcanic heart of Darfur.
Futa Jallon|11.4|-12.2|M|Highlands from which the Gambia and Senegal descend.
Bandiagara|14.3|-3.4|M|Great escarpment south of the Niger.
Niger|18.0|-0.9|W|The river of the Sudan, whose course puzzled geographers until 1830.
Senegal|16.3|-13.6|W|River long taken for a western Nile.
Gambia|13.45|-14.6|W|River road used by traders and by Mungo Park.
Bani|13.0|-5.2|W|Tributary that joins the Niger below Djenne.
Faleme|12.8|-12.1|W|Tributary of the Senegal beside Bambuk.
Black Volta|11.0|-3.6|W|River passing the Lobi goldfield.
Benue|8.0|8.9|W|Great eastern tributary of the Niger.
Nile|25.6|32.6|W|Egypt's river, which medieval writers often confused with the Niger.
Lake Chad|13.3|14.1|W|Inland sea of Bornu and Kanem, shown larger than today.
Lake Debo|15.3|-4.1|W|Floodwater lake above Timbuktu.
Mediterranean Sea|35.6|17.6|W|The Roman sea, busy with Genoese, Pisan, Venetian and Catalan shipping.
Sea of Darkness|22.6|-22.6|W|Arab name for the unknown Atlantic.
Gulf of Guinea|3.8|2.8|W|Reached by the Portuguese in the 1470s.
Red Sea|26.0|35.0|W|Crossed by West African pilgrims on the way to Mecca.
Strait of Gibraltar|36.0|-7.6|W|The Pillars of Hercules.
Cape Bojador|26.13|-14.5|I|Barrier of dread until Gil Eannes passed it in 1434.
Cape Blanco|20.78|-17.05|I|Reached by the Portuguese about 1441.
Cape Verde|14.74|-17.5|I|Westernmost point of Africa, reached about 1444.
Canary Islands|28.3|-15.6|I|The Fortunate Isles of the ancients.
Madeira|32.75|-17.0|I|Settled by the Portuguese from about 1420.
Cape Verde Islands|15.1|-23.6|I|Portuguese islands trading with the Guinea coast.
Cerne|23.8|-15.9|I|Hanno's Carthaginian trading island. (Position uncertain)
'''
D=[]
for l in RAW.strip().splitlines():
    n,la,lo,k,t=l.split('|'); D.append(dict(n=n,lat=float(la),lon=float(lo),k=k,t=t))
assert len({d['n'] for d in D})==len(D)
P={d['n']:(d['lon'],d['lat']) for d in D}
ROUTES=[
('Taghaza road','The classic gold and salt road from Fez to Timbuktu.',['Fez','Sijilmasa','Taghaza','Taodeni','Arawan','Timbuktu']),
('Walata road','Ibn Battuta\'s way south in 1352, continuing to Mali.',['Taghaza','Walata','Kumbi Saleh','Bamako','Niani']),
('Western road','The Almoravid country, from the Sus to Awdaghust and Ghana.',['Marrakech','Taroudant','Nul Lamta','Idjil','Wadan','Awdaghust','Kumbi Saleh']),
('Tuat road','From Tlemcen through the oases to Gao and Timbuktu.',['Tlemcen','Figuig','Gurara','Tamentit','In Salah','Tadmekka','Gao']),
('',0,['Tamentit',(-2.2,23),'Arawan']),
('Wargla road','The old Ibadi road to Tadmekka.',['Bougie','Tuggurt','Wargla','In Salah']),
('Ghadames road','From Tripoli and Tunis through Ghat and Air to Hausaland.',['Tripoli','Ghadames','Ghat','Assode','Agades','Katsina','Kano']),
('',0,['Tunis','Gabes','Ghadames']),
('Bornu road','The ancient road through the Fezzan and Kawar to Lake Chad.',['Tripoli','Murzuk','Bilma',(13.4,15.2),'Kukawa','Gazargamu']),
('Cairo road','The pilgrim and trade road between the Niger and Egypt.',['Gao','Takedda','Ghat','Murzuk','Zawila','Awjila','Siwa','Cairo']),
('Wadai road','A 19th century road by Kufra.',['Benghazi','Awjila','Kufra','Wara']),
('Forty Days Road','Darfur to the Nile.',['Kobbei',(28.8,21.2),'Asyut']),
('Kola and gold roads','Dyula paths between the forest and the Niger.',['Djenne','Bobo Dioulasso','Kong','Begho','Elmina']),
('',0,['Kano','Zaria','Bussa','Salaga','Begho']),
('Maghreb road','Between the northern ends of the desert roads.',['Marrakech','Fez','Tlemcen']),
('Hausa and Bornu road','From Kano to Lake Chad.',['Kano','Gazargamu']),
('Judar Pasha, 1591','The Moroccan march on Songhai. Course approximate.',['Marrakech',(-6.2,30.2),(-5.6,26),(-3.0,20.5),(-1.6,17.6),'Tondibi','Gao']),
]
