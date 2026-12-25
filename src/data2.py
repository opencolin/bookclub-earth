from data import P
# title|short year|lat|lon|note|search term|campaign key
W_='''
Rome destroys Carthage|146 BC|36.85|10.33|Rome ends the Third Punic War by razing the city that had dominated trade on this coast.|Carthage|
Balbus marches on the Garamantes|19 BC|26.54|13.06|Cornelius Balbus leads a Roman column across the desert and takes Garama, capital of the Fezzan.|Balbus|Roman march to Garama
Almoravids take Sijilmasa|c. 1054|31.28|-4.28|The veiled Sanhaja seize the northern gate of the gold trade. Exact dates in the 1050s vary.|Sijilmasa|Almoravid advance
Almoravids storm Awdaghust|c. 1054|17.42|-10.4|The southern market, then under Ghana's authority, falls to the same movement, giving it both ends of the western road.|Almoravids|Almoravid advance
Ghana and the Almoravids|1076|15.77|-7.97|The traditional date for an Almoravid conquest of Ghana. Many historians now doubt that a conquest took place.|Ghana|Almoravid advance
Battle of Zallaqa|1086|38.98|-6.85|Yusuf ibn Tashfin crosses into Spain and defeats Alfonso VI near Badajoz.|Yusuf|Almoravid advance
Almohads take Marrakech|1147|31.63|-7.99|The Masmuda of the High Atlas overthrow the Almoravids in their own capital.|Almohads|
Las Navas de Tolosa|1212|38.34|-3.55|A coalition of Christian kingdoms breaks Almohad power in Spain.|Almohads|
Battle of Kirina|c. 1235|12.2|-8.25|Sundiata defeats Sumanguru of the Soso and founds the empire of Mali. The site is approximate.|Sundiata|
Mossi raid on Timbuktu|c. 1337|16.77|-3.01|Mossi horsemen sack Timbuktu while it is under Mali. The date is approximate.|Mossi|
Bulala drive out the Kanem kings|late 1300s|14.2|16.0|The Sayfawa rulers abandon Kanem and rebuild their state west of Lake Chad as Bornu.|Bulala|
Portugal captures Ceuta|1415|35.89|-5.31|The Portuguese gain a foothold in Africa, and with it news of the desert gold trade.|Ceuta|
Sonni Ali takes Timbuktu|1468|16.77|-3.01|Songhai expels the Tuareg from the city. Scholars flee to Walata.|Sonni Ali|Songhai expansion
Siege of Djenne|c. 1473|13.9|-4.55|Sonni Ali wins the river city after a long blockade. Dates between 1473 and 1475 are given.|Sonni Ali|Songhai expansion
Mossi sack Walata|1480|17.3|-7.03|The Mossi raid deep into the Sahel before Sonni Ali drives them back.|Mossi|
Fall of Granada|1492|37.18|-3.6|Castile and Aragon end Muslim rule in Spain. Many exiles cross to Morocco, Leo Africanus's family among them.|Granada|
Askia Muhammad subdues Agades|c. 1515|16.97|7.99|Songhai extends its reach over Air and the roads to Hausaland.|Agades|Songhai expansion
Songhai sacks Mali's capital|c. 1545|11.38|-8.38|Dawud, brother of the Askia, occupies the capital of a much reduced Mali. Its site is disputed.|Mali|
Ottomans take Tripoli|1551|32.89|13.19|Tripoli passes from the Knights of St John to the Ottomans.|Tripoli|
Battle of the Three Kings|1578|35.0|-5.9|Near El Ksar el Kebir, Morocco destroys a Portuguese army. Ahmad al-Mansur emerges as sultan.|Mansur|
Struggle for Taghaza|1550s to 1580s|23.6|-5.0|Morocco repeatedly presses its claim to the salt mines. Songhai turns to Taodeni.|Taghaza|
Battle of Tondibi|13 March 1591|16.65|-0.25|Judar Pasha's musketeers shatter the army of Askia Ishaq II. Songhai loses Gao and Timbuktu.|Tondibi|Judar Pasha, 1591
Mali defeated at Djenne|1599|13.9|-4.55|Mansa Mahmud IV fails to retake Djenne from its Moroccan garrison.|Jenne|
Battle of Tabkin Kwotto|1804|13.4|5.2|Followers of Usuman dan Fodio defeat the ruler of Gobir. The site is approximate.|Fulani|Sokoto jihad
Fall of Alkalawa|1808|13.7|6.4|The capital of Gobir falls, confirming the Sokoto caliphate. The site is approximate.|Gobir|Sokoto jihad
Gazargamu sacked|1808|13.05|12.3|Jihad forces take the old capital of Bornu, which later rallies under al-Kanemi.|Kanemi|Sokoto jihad
Al-Hajj Umar takes Segu|1861|13.43|-6.27|The Tukulor leader overthrows the Bambara kingdom.|Segu|
'''
CONF=[]
for l in W_.strip().splitlines():
    n,y,la,lo,t,q,c=l.split('|'); CONF.append(dict(n=n,yr=y,lat=float(la),lon=float(lo),t=t,q=q,c=c))
CAMP=[
('Roman march to Garama',[['Tripoli','Ghadames','Germa']]),
('Almoravid advance',[['Azugi','Awdaghust','Kumbi Saleh'],['Azugi',(-9.5,25),(-6,29),'Sijilmasa','Marrakech','Ceuta',(-6.85,38.98)]]),
('Songhai expansion',[['Gao','Timbuktu','Djenne'],['Gao',(4,16.2),'Agades']]),
('Judar Pasha, 1591',[['Marrakech',(-6.2,30.2),(-5.6,26),(-3.0,20.5),(-1.6,17.6),'Tondibi','Gao']]),
('Sokoto jihad',[[(5.2,13.4),(6.4,13.7),'Kano'],['Kano','Gazargamu']]),
]
# road: goods south | goods north | use
RD={
'Taghaza road':('Salt, cloth, copper, horses, books','Gold, ivory, enslaved people','Taghaza','Main artery from the 1300s to the 1500s'),
'Walata road':('Salt, cloth, beads','Gold, enslaved people','Walata','Followed by Ibn Battuta in 1352'),
'Western road':('Salt, wheat, cloth, copper','Gold, ambergris, gum','Audaghost','Strongest from the 900s to the 1200s'),
'Tuat road':('Cloth, dates, tobacco, books','Gold, ivory, enslaved people','Tuat','A main road from the 1300s onward'),
'Wargla road':('Cloth, dates, glassware','Gold, enslaved people','Wargla','An early Ibadi road, busy by the 900s'),
'Ghadames road':('Cloth, arms, paper, beads','Leather, cotton cloth, enslaved people, ostrich feathers','Ghadames','Busy into the 1800s'),
'Bornu road':('Horses, cloth, arms','Enslaved people, ivory, natron','Bilma','The road of Denham and Clapperton in the 1820s'),
'Cairo road':('Cloth, copper goods, books','Gold, enslaved people','Mansa Musa','Eastward link for pilgrims and merchants'),
'Wadai road':('Cloth, arms, tea','Ivory, ostrich feathers, enslaved people','Wadai','Opened in the early 1800s'),
'Forty Days Road':('Cloth, metalwork, beads','Enslaved people, camels, ivory, gum','Darfur','Busiest in the 1700s and 1800s'),
'Kola and gold roads':('Salt, cloth, horses','Kola nuts, gold','kola','Joined the forest to the desert markets'),
'Maghreb road':('Traffic between the coastal states','Traffic between the coastal states','Fez','Links the northern ends of the desert roads'),
'Hausa and Bornu road':('Trade both ways: kola and cloth going east','Natron, salt and horses going west','Bornu','Links Kano with Lake Chad'),
}
VAR={'Djenne':['Jenne','Djenne'],'Awdaghust':['Audaghost','Awdaghust'],'Kumbi Saleh':['Kumbi'],'Walata':['Walata','Oualata'],'Agades':['Agades','Agadez'],'Marrakech':['Marrakesh','Marrakech'],'Songhai people':['Songhai','Songhay'],'Songhai':['Songhai','Songhay'],'Akan goldfields':['Akan','Gold Coast'],'Rabat and Salee':['Salee','Rabat'],'Mossi states':['Mossi'],'Lamtuna':['Lemtuna','Lamtuna'],'Ahaggar Tuareg':['Ahaggar','Hoggar'],'Ahaggar':['Ahaggar','Hoggar'],'Kel Air':['Air'],'Takrur':['Tekrur','Takrur'],'Tadmekka':['Tadmekka','Es Souk'],'Segu':['Segu','Segou'],'Shinqit':['Shingit','Chinguetti'],'Wadan':['Wadan','Ouadane'],'Kukiya':['Kukia','Kukiya'],'Wargla':['Wargla','Ouargla'],'Tuat':['Tuat','Touat'],'Bambuk':['Bambuk','Bambouk'],'Bure':['Bure','Boure'],'Soninke':['Soninke','Sarakole'],'Mandingo':['Mandingo','Mandinka'],'Dyula':['Dyula','Diula'],'Tukulor':['Tukulor','Toucouleur'],'Sanhaja':['Sanhaja','Zenaga'],'Gazargamu':['Gazargamu','Birni'],'Murzuk':['Murzuk','Fezzan'],'Awjila':['Aujila','Augila'],'Taodeni':['Taodeni','Taoudeni'],'Tegidda':['Tegidda','Takedda'],'Futa Jallon':['Futa'],'Tassili n Ajjer':['Tassili'],'Adrar n Iforas':['Iforas'],'Bobo Dioulasso':['Bobo'],'Sea of Darkness':['Sea of Darkness','Atlantic'],'Mediterranean Sea':['Mediterranean'],'Lake Chad':['Chad'],'Lake Debo':['Debo'],'Wagadugu':['Wagadugu','Ouagadougou'],'Kangaba':['Kangaba'],'Idjil':['Idjil','Ijil']}
