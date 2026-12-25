CH=[(1,'Arid Nurse of Lions',1,13),(2,'Carbuncles and Gold',13,27),(3,'Romans and Garamantes',28,44),(4,'The Tuareg and Other Peoples of the Sahara',45,50),(5,'Peoples of the Sudan',50,55),(6,'The Arabs',56,66),(7,'The Almoravids',67,79),(8,'The Gold of Ghana',79,85),(9,'Mansa Musa of Mali',85,91),(10,'Ibn Battuta',91,97),(11,'The Crescent and the Cross',98,108),(12,'The Quest for Gold',108,112),(13,'The Discovery of Guinea',112,119),(14,'Wangara',119,131),(15,'The Songhai',132,142),(16,'Leo Africanus',142,154),(17,'Mulai Ahmad al-Mansur',154,159),(18,'Taghaza',160,164),(19,'The Desert Army',164,172),(20,'The Invasion of the Sudan',173,183),(21,'The Fall of Songhai',183,195),(22,'Adh-Dhahabi',195,206),(23,'The European Penetration of the Interior',207,222),(24,'Bornu, Hausa, and the Fulani Empire of Sokoto',223,236),(25,'The Last of the Caravans',236,251)]
A='''1|Barbary,Saharan Atlas,Mediterranean Sea,Libyan Desert
2|Carthage,Cerne,Cyrene,Nasamones,Tassili n Ajjer,Meroe,Tebu,Tibesti,Rome destroys Carthage
3|Garamantes,Germa,Leptis Magna,Tripolitania,Mauretania,Cyrenaica,Fezzan,Balbus marches on the Garamantes
4|Tuareg,Ahaggar Tuareg,Azger,Iwillimidden,Kel Air,Tebu,Ahaggar,Air,Adrar n Iforas,Assode,Sanhaja,Tenere
5|Hausa,Fulani,Songhai people,Kanuri,Kanembu,Mossi,Soninke,Mandingo,Bilad as-Sudan,Kanem,Bulala,Wolof,Serer,Tukulor,Yoruba,Dogon,Mossi states,Bulala drive out the Kanem kings,Wadai,Darfur,Jebel Marra,Nubia,Dongola
6|Beni Hilal,Beni Sulaim,Kairouan,Egypt,Tahert,Al-Andalus,Cordoba,Ifriqiya,Zanata,Mahdia,Palermo,Strait of Gibraltar,Zawila
7|Lamtuna,Gudala,Lamta,Masmuda,Zenaga,Sanhaja,Azugi,Aghmat,Marrakech,Nul Lamta,Tamdult,Adrar,Sus,Seville,High Atlas,Western road,Almoravids take Sijilmasa,Almoravids storm Awdaghust,Ghana and the Almoravids,Battle of Zallaqa,Almohads take Marrakech,Las Navas de Tolosa,Sijilmasa,Awdaghust
8|Ghana,Kumbi Saleh,Awdaghust,Takrur,Silla,Awlil,Tirekka,Senegal,Soso,Hodh,Idjil,Tadmekka,Diara,Ghana and the Almoravids,Nioro
9|Mali,Niani,Cairo,Battle of Kirina,Mossi raid on Timbuktu,Tlemcen,Cairo road,Alexandria,Kangaba,Bamako,Red Sea,Timbuktu
10|Walata,Takedda,Tegidda,Masufa,Walata road,Tangier,El Djouf,Azawad,Niger,Fez,Taghaza
11|Tunis,Bougie,Bone,Genoa,Pisa,Venice,Marseilles,Barcelona,Majorca,Ceuta,Honein,Oran,Gabes,Djerba,Portugal captures Ceuta,Wargla road,Algiers
12|Tuat,Tamentit,Gurara,In Salah,Tuat road,Majorca,Figuig
13|Lisbon,Arguin,Cape Bojador,Cape Blanco,Cape Verde,Cape Verde Islands,Canary Islands,Madeira,Elmina,Gold Coast,Gulf of Guinea,Sea of Darkness,Rio de Oro,Wadan,Guinea,Benin,Gambia,Jolof
14|Wangara,Bambuk,Bure,Lobi,Akan goldfields,Akan,Ashanti,Kumasi,Dyula,Black Volta,Faleme,Begho,Kong,Kola and gold roads,Bobo Dioulasso,Gonja,Salaga,Futa Jallon
15|Songhai,Gao,Kukiya,Sorko,Hombori,Djenne,Masina,Walata,Sonni Ali takes Timbuktu,Siege of Djenne,Mossi sack Walata,Askia Muhammad subdues Agades,Bani,Bandiagara,Lake Debo,Nema,Say
16|Granada,Fez,Timbuktu,Agades,Kabara,Fall of Granada,Almeria,Morocco,Maghreb road,Kano,Songhai sacks Mali's capital,Zaria,Katsina,Djenne
17|Marrakech,Morocco,Battle of the Three Kings,Ottomans take Tripoli
18|Taghaza,Taodeni,Struggle for Taghaza,Taghaza road
19|Judar Pasha 1591,Draa,Taroudant
20|Tondibi,Battle of Tondibi,Gao,Arawan,Kabara
21|Songhai,Djenne,Mali defeated at Djenne,Timbuktu
22|Morocco,Meknes,Rabat and Salee,Bambara,Segu,Marrakech
23|Segu,Sansanding,Bussa,Gambia,Niger,Murzuk,Tripoli,Kaarta,Al-Hajj Umar takes Segu,Melilla,Nupe,Benue,Lake Chad,Elmina
24|Bornu,Hausaland,Sokoto,Gobir,Kebbi,Kano,Katsina,Zaria,Daura,Gazargamu,Kukawa,Njimi,Kanem,Lake Chad,Battle of Tabkin Kwotto,Fall of Alkalawa,Gazargamu sacked,Hausa and Bornu road
25|Ghadames,Ghat,Murzuk,Bilma,Kawar,Kufra,Awjila,Siwa,Benghazi,Wara,Kobbei,Asyut,Aswan,Nile,Zinder,Tuggurt,Wargla,Tripoli,Tafilalt,Sijilmasa,Tanezrouft,Tishit,Shinqit,Beni Hassan,Wagadugu,Wadai,Ghadames road,Bornu road,Wadai road,Forty Days Road,Agades'''
BK={}
for l in A.splitlines():
    c,ns=l.split('|')
    for n in ns.split(','): BK.setdefault(n.replace('Judar Pasha 1591','Judar Pasha, 1591'),[]).append([int(c)])
PG={('Garamantes',3):31,('Balbus marches on the Garamantes',3):32,('Beni Hilal',1):5,('Mansa',9):86,('Takedda',10):96,('Tamentit',12):110,('Bambuk',14):121,('Bure',14):121,('Lobi',14):121,('Akan goldfields',14):121,('Gao',15):133,('Gao',16):150,('Taghaza',18):161,('Struggle for Taghaza',18):163,('Cairo',9):86,('Kumbi Saleh',8):83,('Battle of the Three Kings',17):157,('Gao',20):175,('Taghaza road',25):238,('Bilma',25):245,('Kawar',25):245,('Bornu road',25):245,('Elmina',23):210,('Songhai people',15):132,('Tuareg',4):46}
def pages(n):
    r=[]
    for (c,) in BK.get(n,[])[:3]: r.append([c,PG.get((n,c),CH[c-1][2])])
    return r
