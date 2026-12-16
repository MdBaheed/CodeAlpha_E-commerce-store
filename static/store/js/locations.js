// Rich State -> District -> City dataset for Gadget Grove Checkout autocomplete
const LOCATION_DATA = {
  "Andhra Pradesh": {
    "Anantapur": ["Anantapur", "Dharmavaram", "Guntakal", "Hindupur", "Tadipatri"],
    "Chittoor": ["Chittoor", "Madanapalle", "Nagari", "Palamaner", "Punganur"],
    "East Godavari": ["Kakinada", "Rajahmundry", "Amalapuram", "Mandapeta", "Peddapuram"],
    "Guntur": ["Guntur", "Tenali", "Mangalagiri", "Narasaraopet", "Bapatla"],
    "Krishna": ["Vijayawada", "Machilipatnam", "Gudivada", "Nuzvid", "Jaggayyapeta"],
    "Kurnool": ["Kurnool", "Nandyal", "Adoni", "Yemmiganur", "Dhone"],
    "Nellore": ["Nellore", "Gudur", "Kavali", "Atmakur", "Sullurpeta"],
    "Prakasam": ["Ongole", "Chirala", "Markapur", "Kandukur", "Addanki"],
    "Srikakulam": ["Srikakulam", "Palasa", "Amadalavalasa", "Ichchapuram", "Rajam"],
    "Tirupati": ["Tirupati", "Srikalahasti", "Renigunta", "Chandragiri", "Gudur"],
    "Visakhapatnam": ["Visakhapatnam", "Anakapalle", "Bheemunipatnam", "Narsipatnam", "Yelamanchili"],
    "Vizianagaram": ["Vizianagaram", "Bobbili", "Parvathipuram", "Salur", "Cheepurupalli"],
    "West Godavari": ["Eluru", "Bhimavaram", "Tadepalligudem", "Tanuku", "Narasapuram"]
  },
  "Arunachal Pradesh": {
    "Changlang": ["Changlang", "Miao", "Jairampur", "Nampong"],
    "East Siang": ["Pasighat", "Ruksin", "Mebo"],
    "Lower Subansiri": ["Ziro", "Hapoli", "Yachuli"],
    "Papum Pare": ["Itanagar", "Naharlagun", "Doimukh", "Banderdewa"],
    "Tawang": ["Tawang", "Lumla", "Jang"],
    "West Kameng": ["Bomdila", "Dirang", "Rupa"]
  },
  "Assam": {
    "Cachar": ["Silchar", "Lakhipur", "Sonai", "Udharbond"],
    "Dibrugarh": ["Dibrugarh", "Naharkatiya", "Chabua", "Moran"],
    "Jorhat": ["Jorhat", "Mariani", "Titabor", "Teok"],
    "Kamrup Metropolitan": ["Guwahati", "Dispur", "Sonapur", "North Guwahati"],
    "Nagaon": ["Nagaon", "Hojai", "Lumding", "Dhing", "Kampur"],
    "Sivasagar": ["Sivasagar", "Nazira", "Amguri", "Sonari"],
    "Sonitpur": ["Tezpur", "Dhekiajuli", "Rangapara", "Gohpur"],
    "Tinsukia": ["Tinsukia", "Digboi", "Margherita", "Doom Dooma"]
  },
  "Bihar": {
    "Bhagalpur": ["Bhagalpur", "Sultanganj", "Kahalgaon", "Naugachhia"],
    "Darbhanga": ["Darbhanga", "Benipur", "Jale", "Laheriasarai"],
    "Gaya": ["Gaya", "Bodh Gaya", "Sherghati", "Tekari"],
    "Muzaffarpur": ["Muzaffarpur", "Motipur", "Kanti", "Sakra"],
    "Nalanda": ["Bihar Sharif", "Rajgir", "Hilsa", "Islampur"],
    "Patna": ["Patna", "Danapur", "Barh", "Mokama", "Masaurhi", "Phulwari Sharif"],
    "Purnia": ["Purnia", "Banmankhi", "Kasba", "Dhamdaha"],
    "Rohtas": ["Sasaram", "Dehri", "Bikramganj", "Nokha"]
  },
  "Chhattisgarh": {
    "Bastar": ["Jagdalpur", "Kondagaon", "Bastar"],
    "Bilaspur": ["Bilaspur", "Takhatpur", "Kota", "Ratanpur"],
    "Durg": ["Durg", "Bhilai", "Patan", "Kumhari"],
    "Korba": ["Korba", "Katghora", "Dipka", "Pali"],
    "Raigarh": ["Raigarh", "Kharsia", "Sarangarh", "Gharghoda"],
    "Raipur": ["Raipur", "Naya Raipur", "Arang", "Abhanpur", "Tilda"],
    "Rajnandgaon": ["Rajnandgaon", "Dongargarh", "Khairagarh"]
  },
  "Delhi (NCT)": {
    "Central Delhi": ["Connaught Place", "Karol Bagh", "Daryaganj", "Paharganj"],
    "East Delhi": ["Preet Vihar", "Mayur Vihar", "Laxmi Nagar", "Shahdara"],
    "New Delhi": ["New Delhi", "Chanakyapuri", "Vasant Vihar", "Delhi Cantt"],
    "North Delhi": ["Civil Lines", "Model Town", "Rohini", "Pitampura"],
    "South Delhi": ["Hauz Khas", "Saket", "Greater Kailash", "Mehrauli", "Lajpat Nagar"],
    "West Delhi": ["Janakpuri", "Rajouri Garden", "Dwarka", "Punjabi Bagh"]
  },
  "Goa": {
    "North Goa": ["Panaji", "Mapusa", "Calangute", "Candolim", "Bicholim", "Ponda"],
    "South Goa": ["Margao", "Vasco da Gama", "Curchorem", "Canacona", "Quepem"]
  },
  "Gujarat": {
    "Ahmedabad": ["Ahmedabad", "Sanand", "Dholka", "Viramgam", "Bavla"],
    "Anand": ["Anand", "Vallabh Vidyanagar", "Petlad", "Khambhat", "Borsad"],
    "Bhavnagar": ["Bhavnagar", "Mahuva", "Palitana", "Sihor", "Talaja"],
    "Gandhinagar": ["Gandhinagar", "Kalol", "Dehgam", "Mansa"],
    "Jamnagar": ["Jamnagar", "Dhrol", "Kalavad", "Sikka"],
    "Kutch": ["Bhuj", "Gandhidham", "Anjar", "Mandvi", "Mundra"],
    "Rajkot": ["Rajkot", "Gondal", "Jetpur", "Dhoraji", "Jasdan"],
    "Surat": ["Surat", "Bardoli", "Navsari", "Kadodara", "Vyara"],
    "Vadodara": ["Vadodara", "Dabhoi", "Padra", "Karjan", "Savli"]
  },
  "Haryana": {
    "Ambala": ["Ambala", "Ambala Cantt", "Naraingarh", "Barara"],
    "Faridabad": ["Faridabad", "Ballabgarh", "Tigaon"],
    "Gurugram": ["Gurugram", "Sohna", "Manesar", "Pataudi"],
    "Hisar": ["Hisar", "Hansi", "Barwala", "Narnaund"],
    "Karnal": ["Karnal", "Gharaunda", "Nilokheri", "Assandh"],
    "Kurukshetra": ["Thanesar", "Pehowa", "Shahabad", "Ladwa"],
    "Panipat": ["Panipat", "Samalkha", "Israna"],
    "Rohtak": ["Rohtak", "Meham", "Kalanaur"]
  },
  "Himachal Pradesh": {
    "Kangra": ["Dharamshala", "Palampur", "Kangra", "Nurpur", "Baijnath"],
    "Kullu": ["Kullu", "Manali", "Bhuntar", "Banjar"],
    "Mandi": ["Mandi", "Sundernagar", "Jogindernagar", "Ner Chowk"],
    "Shimla": ["Shimla", "Rampur", "Rohru", "Theog"],
    "Solan": ["Solan", "Baddi", "Nalagarh", "Parwanoo", "Kasauli"]
  },
  "Jammu & Kashmir": {
    "Anantnag": ["Anantnag", "Pahalgam", "Bijbehara", "Kokernag"],
    "Baramulla": ["Baramulla", "Sopore", "Gulmarg", "Pattan"],
    "Jammu": ["Jammu", "Akhnoor", "R.S. Pura", "Bishnah"],
    "Srinagar": ["Srinagar", "Hazratbal", "Sonwar", "Bemina"],
    "Udhampur": ["Udhampur", "Ramnagar", "Chenani"]
  },
  "Jharkhand": {
    "Bokaro": ["Bokaro Steel City", "Chas", "Phusro", "Bermo"],
    "Deoghar": ["Deoghar", "Madhupur", "Jasidih"],
    "Dhanbad": ["Dhanbad", "Jharia", "Sindri", "Katras"],
    "East Singhbhum": ["Jamshedpur", "Ghatshila", "Chakulia"],
    "Hazaribagh": ["Hazaribagh", "Barhi", "Ichak"],
    "Ranchi": ["Ranchi", "Bundu", "Kanke", "Namkum"]
  },
  "Karnataka": {
    "Bagalkot": ["Bagalkot", "Jamkhandi", "Mudhol", "Badami"],
    "Ballari": ["Ballari", "Hosapete", "Siruguppa", "Sandur"],
    "Belagavi": ["Belagavi", "Gokak", "Athani", "Chikkodi", "Bailhongal"],
    "Bengaluru Rural": ["Devanahalli", "Doddaballapura", "Hoskote", "Nelamangala"],
    "Bengaluru Urban": ["Bengaluru", "Yelahanka", "Whitefield", "Electronic City", "Kengeri", "Anekal"],
    "Bidar": ["Bidar", "Basavakalyan", "Bhalki", "Humnabad"],
    "Chikkamagaluru": ["Chikkamagaluru", "Kadur", "Tarikere", "Mudigere"],
    "Dakshina Kannada": ["Mangaluru", "Puttur", "Bantwal", "Moodabidri", "Sullia"],
    "Davanagere": ["Davanagere", "Harihar", "Channagiri", "Honnali"],
    "Dharwad": ["Hubballi", "Dharwad", "Kalghatgi", "Kundgol"],
    "Hassan": ["Hassan", "Arsikere", "Channarayapatna", "Sakleshpur"],
    "Kalaburagi": ["Kalaburagi", "Sedam", "Shahabad", "Aland"],
    "Kodagu": ["Madikeri", "Kushalnagar", "Virajpet", "Somwarpet"],
    "Kolar": ["Kolar", "Bangarapet", "Malur", "Mulbagal"],
    "Mandya": ["Mandya", "Maddur", "Malavalli", "Pandavapura", "Srirangapatna"],
    "Mysuru": ["Mysuru", "Nanjangud", "Hunsur", "T. Narasipura", "K.R. Nagar"],
    "Shivamogga": ["Shivamogga", "Bhadravati", "Sagara", "Shikaripura", "Thirthahalli"],
    "Tumakuru": ["Tumakuru", "Tiptur", "Sira", "Kunigal", "Gubbi"],
    "Udupi": ["Udupi", "Manipal", "Kundapura", "Karkala"],
    "Uttara Kannada": ["Karwar", "Sirsi", "Bhatkal", "Kumta", "Dandeli"]
  },
  "Kerala": {
    "Alappuzha": ["Alappuzha", "Cherthala", "Kayamkulam", "Chengannur", "Mavelikara"],
    "Ernakulam": ["Kochi", "Aluva", "Perumbavoor", "Muvattupuzha", "Kothamangalam", "Tripunithura"],
    "Idukki": ["Thodupuzha", "Munnar", "Kattappana", "Adimali"],
    "Kannur": ["Kannur", "Thalassery", "Payyanur", "Taliparamba", "Mattannur"],
    "Kasaragod": ["Kasaragod", "Kanhangad", "Nileshwaram", "Uppala"],
    "Kollam": ["Kollam", "Karunagappally", "Punalur", "Kottarakkara", "Paravur"],
    "Kottayam": ["Kottayam", "Changanassery", "Pala", "Ettumanoor", "Vaikom"],
    "Kozhikode": ["Kozhikode", "Vadakara", "Koyilandy", "Ramanattukara", "Feroke"],
    "Malappuram": ["Malappuram", "Manjeri", "Tirur", "Perinthalmanna", "Ponnani", "Kottakkal"],
    "Palakkad": ["Palakkad", "Ottapalam", "Shornur", "Chittur", "Mannarkkad"],
    "Pathanamthitta": ["Pathanamthitta", "Thiruvalla", "Adoor", "Pandalam"],
    "Thiruvananthapuram": ["Thiruvananthapuram", "Neyyattinkara", "Attingal", "Nedumangad", "Varkala"],
    "Thrissur": ["Thrissur", "Chalakudy", "Irinjalakuda", "Kodungallur", "Guruvayur", "Kunnamkulam"],
    "Wayanad": ["Kalpetta", "Sulthan Bathery", "Mananthavady"]
  },
  "Madhya Pradesh": {
    "Bhopal": ["Bhopal", "Berasia", "Kolar"],
    "Gwalior": ["Gwalior", "Dabra", "Bhitarwar"],
    "Indore": ["Indore", "Mhow", "Depalpur", "Sanwer"],
    "Jabalpur": ["Jabalpur", "Sihora", "Patan", "Panagar"],
    "Rewa": ["Rewa", "Mauganj", "Teonthar"],
    "Sagar": ["Sagar", "Bina", "Khurai", "Rehli"],
    "Satna": ["Satna", "Maihar", "Nagod", "Chitrakoot"],
    "Ujjain": ["Ujjain", "Nagda", "Barnagar", "Khachrod"]
  },
  "Maharashtra": {
    "Ahmednagar": ["Ahmednagar", "Sangamner", "Shirdi", "Kopargaon", "Shrirampur"],
    "Akola": ["Akola", "Akot", "Balapur", "Murtizapur"],
    "Amravati": ["Amravati", "Achalpur", "Anjangaon", "Warud"],
    "Aurangabad (Chhatrapati Sambhajinagar)": ["Chhatrapati Sambhajinagar", "Paithan", "Kannad", "Vaijapur"],
    "Jalgaon": ["Jalgaon", "Bhusawal", "Chalisgaon", "Amalner", "Pachora"],
    "Kolhapur": ["Kolhapur", "Ichalkaranji", "Jaysingpur", "Gadhinglaj"],
    "Latur": ["Latur", "Udgir", "Ausa", "Nilanga"],
    "Mumbai City": ["Mumbai", "Colaba", "Dadar", "Lower Parel", "Worli"],
    "Mumbai Suburban": ["Andheri", "Bandra", "Borivali", "Kurla", "Malad", "Powai"],
    "Nagpur": ["Nagpur", "Kamptee", "Katol", "Umred", "Hingna"],
    "Nanded": ["Nanded", "Deglur", "Kinwat", "Mukhed"],
    "Nashik": ["Nashik", "Malegaon", "Sinnar", "Igatpuri", "Manmad"],
    "Palghar": ["Vasai-Virar", "Palghar", "Boisar", "Dahanu"],
    "Pune": ["Pune", "Pimpri-Chinchwad", "Baramati", "Lonavala", "Talegaon", "Chakan"],
    "Raigad": ["Panvel", "Alibag", "Khopoli", "Karjat", "Mahad"],
    "Ratnagiri": ["Ratnagiri", "Chiplun", "Khed", "Dapoli"],
    "Sangli": ["Sangli", "Miraj", "Islampur", "Vita"],
    "Satara": ["Satara", "Karad", "Phaltan", "Wai", "Mahabaleshwar"],
    "Solapur": ["Solapur", "Pandharpur", "Barshi", "Akkalkot"],
    "Thane": ["Thane", "Kalyan-Dombivli", "Navi Mumbai", "Ulhasnagar", "Bhiwandi", "Ambernath"]
  },
  "Manipur": {
    "Bishnupur": ["Bishnupur", "Moirang", "Nambol"],
    "Churachandpur": ["Churachandpur", "Lamka", "Singngat"],
    "Imphal East": ["Porompat", "Sawombung", "Jiribam"],
    "Imphal West": ["Imphal", "Lamphelpat", "Singjamei", "Mayang Imphal"],
    "Thoubal": ["Thoubal", "Kakching", "Lilong"]
  },
  "Meghalaya": {
    "East Jaintia Hills": ["Khliehriat", "Sutnga"],
    "East Khasi Hills": ["Shillong", "Sohra (Cherrapunji)", "Mawphlang"],
    "Ri-Bhoi": ["Nongpoh", "Byrnihat", "Umiam"],
    "West Garo Hills": ["Tura", "Dalu", "Phulbari"]
  },
  "Mizoram": {
    "Aizawl": ["Aizawl", "Sairang", "Darlawn"],
    "Champhai": ["Champhai", "Khawzawl"],
    "Lunglei": ["Lunglei", "Tlabung", "Hnahthial"]
  },
  "Nagaland": {
    "Dimapur": ["Dimapur", "Chumoukedima", "Medziphema"],
    "Kohima": ["Kohima", "Tseminyu", "Jakhama"],
    "Mokokchung": ["Mokokchung", "Tuli", "Changtongya"]
  },
  "Odisha": {
    "Balasore": ["Balasore", "Jaleswar", "Soro", "Nilagiri"],
    "Cuttack": ["Cuttack", "Choudwar", "Athagarh", "Banki"],
    "Ganjam": ["Brahmapur", "Chhatrapur", "Bhanjanagar", "Hinjilicut"],
    "Khordha": ["Bhubaneswar", "Khordha", "Jatni", "Balugaon"],
    "Puri": ["Puri", "Konark", "Pipili", "Nimapada"],
    "Sambalpur": ["Sambalpur", "Burla", "Hirakud", "Rairakhol"],
    "Sundargarh": ["Rourkela", "Sundargarh", "Rajgangpur", "Biramitrapur"]
  },
  "Puducherry": {
    "Karaikal": ["Karaikal", "Thirunallar"],
    "Mahe": ["Mahe", "Palloor"],
    "Puducherry": ["Puducherry", "Oulgaret", "Villianur", "Ariyankuppam"],
    "Yanam": ["Yanam"]
  },
  "Punjab": {
    "Amritsar": ["Amritsar", "Ajnala", "Jandiala Guru", "Majitha"],
    "Bathinda": ["Bathinda", "Rampura Phul", "Talwandi Sabo", "Maur"],
    "Hoshiarpur": ["Hoshiarpur", "Dasuya", "Mukerian", "Garhshankar"],
    "Jalandhar": ["Jalandhar", "Phagwara", "Nakodar", "Phillaur", "Kartarpur"],
    "Ludhiana": ["Ludhiana", "Khanna", "Jagraon", "Samrala", "Raikot"],
    "Mohali (SAS Nagar)": ["Mohali", "Zirakpur", "Kharar", "Derabassi"],
    "Patiala": ["Patiala", "Rajpura", "Nabha", "Samana"]
  },
  "Rajasthan": {
    "Ajmer": ["Ajmer", "Kishangarh", "Beawar", "Pushkar", "Nasirabad"],
    "Alwar": ["Alwar", "Bhiwadi", "Behror", "Tijara"],
    "Bikaner": ["Bikaner", "Nokha", "Sri Dungargarh", "Lunkaransar"],
    "Jaipur": ["Jaipur", "Chomu", "Kotputli", "Shahpura", "Sanganer"],
    "Jodhpur": ["Jodhpur", "Phalodi", "Bilara", "Pipar City"],
    "Kota": ["Kota", "Ramganj Mandi", "Sangod", "Kaithoon"],
    "Sikar": ["Sikar", "Fatehpur", "Neem Ka Thana", "Laxmangarh"],
    "Udaipur": ["Udaipur", "Salumbar", "Fatehnagar", "Kherwara"]
  },
  "Sikkim": {
    "East Sikkim (Gangtok)": ["Gangtok", "Rangpo", "Singtam", "Pakyong"],
    "South Sikkim (Namchi)": ["Namchi", "Jorethang", "Ravangla"],
    "West Sikkim (Gyalshing)": ["Gyalshing", "Pelling", "Soreng"]
  },
  "Tamil Nadu": {
    "Ariyalur": ["Ariyalur", "Jayankondam", "Sendurai"],
    "Chengalpattu": ["Chengalpattu", "Tambaram", "Pallavaram", "Mahabalipuram", "Guduvanchery"],
    "Chennai": ["Chennai", "Adyar", "Anna Nagar", "T. Nagar", "Velachery", "Mylapore", "Guindy"],
    "Coimbatore": ["Coimbatore", "Pollachi", "Mettupalayam", "Sulur", "Valparai"],
    "Cuddalore": ["Cuddalore", "Chidambaram", "Neyveli", "Panruti", "Virudhachalam"],
    "Dharmapuri": ["Dharmapuri", "Harur", "Palacode", "Pennagaram"],
    "Dindigul": ["Dindigul", "Palani", "Kodaikanal", "Oddanchatram", "Batlagundu"],
    "Erode": ["Erode", "Gobichettipalayam", "Sathyamangalam", "Bhavani", "Perundurai"],
    "Kanchipuram": ["Kanchipuram", "Sriperumbudur", "Walajabad", "Uthiramerur"],
    "Kanyakumari": ["Nagercoil", "Marthandam", "Colachel", "Kanyakumari", "Padmanabhapuram"],
    "Karur": ["Karur", "Kulithalai", "Aravakurichi", "Krishnarayapuram"],
    "Krishnagiri": ["Hosur", "Krishnagiri", "Denkanikottai", "Bargur"],
    "Madurai": ["Madurai", "Melur", "Thirumangalam", "Usilampatti", "Vadipatti"],
    "Nagapattinam": ["Nagapattinam", "Vedaranyam", "Kilvelur"],
    "Namakkal": ["Namakkal", "Tiruchengode", "Rasipuram", "Paramathi Velur"],
    "Nilgiris": ["Ooty (Udhagamandalam)", "Coonoor", "Kotagiri", "Gudalur"],
    "Perambalur": ["Perambalur", "Kunnam", "Veppanthattai"],
    "Pudukkottai": ["Pudukkottai", "Aranthangi", "Alangudi", "Illuppur"],
    "Ramanathapuram": ["Ramanathapuram", "Rameswaram", "Paramakudi", "Kilakarai"],
    "Ranipet": ["Ranipet", "Arcot", "Walajapet", "Arakkonam"],
    "Salem": ["Salem", "Mettur", "Attur", "Omalur", "Sankari"],
    "Sivaganga": ["Sivaganga", "Karaikudi", "Devakottai", "Manamadurai"],
    "Thanjavur": ["Thanjavur", "Kumbakonam", "Pattukkottai", "Orathanadu"],
    "Theni": ["Theni", "Bodinayakanur", "Periyakulam", "Cumbum", "Uthamapalayam"],
    "Thoothukudi": ["Thoothukudi", "Kovilpatti", "Tiruchendur", "Kayalpattinam"],
    "Tiruchirappalli": ["Tiruchirappalli", "Srirangam", "Manapparai", "Lalgudi", "Musiri", "Thuraiyur"],
    "Tirunelveli": ["Tirunelveli", "Palayamkottai", "Ambasamudram", "Nanguneri"],
    "Tiruppur": ["Tiruppur", "Avinashi", "Udumalaipettai", "Dharapuram", "Palladam"],
    "Tiruvallur": ["Tiruvallur", "Avadi", "Ambattur", "Ponneri", "Gummidipoondi"],
    "Tiruvannamalai": ["Tiruvannamalai", "Arni", "Cheyyar", "Polur", "Vandavasi"],
    "Vellore": ["Vellore", "Katpadi", "Gudiyatham", "Pernambut"],
    "Viluppuram": ["Viluppuram", "Tindivanam", "Gingee", "Vikravandi"],
    "Virudhunagar": ["Virudhunagar", "Sivakasi", "Rajapalayam", "Srivilliputhur", "Aruppukkottai"]
  },
  "Telangana": {
    "Adilabad": ["Adilabad", "Utnoor", "Boath"],
    "Hanumakonda": ["Hanumakonda", "Kazipet", "Parkal"],
    "Hyderabad": ["Hyderabad", "Secunderabad", "Banjara Hills", "Jubilee Hills", "Charminar"],
    "Karimnagar": ["Karimnagar", "Huzurabad", "Jammikunta"],
    "Khammam": ["Khammam", "Sathupalli", "Madhira", "Wyra"],
    "Mahabubnagar": ["Mahabubnagar", "Jadcherla", "Narayanpet"],
    "Medchal-Malkajgiri": ["Kukatpally", "Uppal", "Alwal", "Kompally", "Malkajgiri"],
    "Nalgonda": ["Nalgonda", "Miryalaguda", "Devarakonda"],
    "Nizamabad": ["Nizamabad", "Bodhan", "Armoor"],
    "Rangareddy": ["Gachibowli", "Madhapur", "Shamshabad", "LB Nagar", "Ibrahimpatnam"],
    "Sangareddy": ["Sangareddy", "Patancheru", "Zaheerabad", "Siddipet"],
    "Warangal": ["Warangal", "Narsampet", "Wardhannapet"]
  },
  "Tripura": {
    "Gomati": ["Udaipur", "Amarpur", "Kakraban"],
    "North Tripura": ["Dharmanagar", "Kanchanpur", "Panisagar"],
    "West Tripura": ["Agartala", "Jirania", "Mohanpur"]
  },
  "Uttar Pradesh": {
    "Agra": ["Agra", "Fatehpur Sikri", "Firozabad", "Etmadpur"],
    "Aligarh": ["Aligarh", "Khair", "Atrauli", "Iglas"],
    "Ayodhya": ["Ayodhya", "Faizabad", "Bikapur", "Rudauli"],
    "Bareilly": ["Bareilly", "Aonla", "Baheri", "Faridpur"],
    "Gautam Buddha Nagar": ["Noida", "Greater Noida", "Dadri", "Jewar"],
    "Ghaziabad": ["Ghaziabad", "Modinagar", "Loni", "Muradnagar"],
    "Gorakhpur": ["Gorakhpur", "Sahjanwa", "Chauri Chaura", "Bansgaon"],
    "Jhansi": ["Jhansi", "Mauranipur", "Babina", "Moth"],
    "Kanpur Nagar": ["Kanpur", "Bithoor", "Bilhaur", "Ghatampur"],
    "Lucknow": ["Lucknow", "Malihabad", "Mohanlalganj", "Bakshi Ka Talab"],
    "Mathura": ["Mathura", "Vrindavan", "Govardhan", "Kosi Kalan"],
    "Meerut": ["Meerut", "Mawana", "Sardhana", "Hastinapur"],
    "Moradabad": ["Moradabad", "Bilari", "Thakurdwara", "Kanth"],
    "Prayagraj": ["Prayagraj", "Phulpur", "Soraon", "Handia"],
    "Varanasi": ["Varanasi", "Ramnagar", "Pindra", "Mughalsarai"]
  },
  "Uttarakhand": {
    "Almora": ["Almora", "Ranikhet", "Dwarahat"],
    "Dehradun": ["Dehradun", "Rishikesh", "Mussoorie", "Vikasnagar", "Doiwala"],
    "Haridwar": ["Haridwar", "Roorkee", "Laksar", "Manglaur"],
    "Nainital": ["Nainital", "Haldwani", "Ramnagar", "Bhimtal", "Kathgodam"],
    "Udham Singh Nagar": ["Rudrapur", "Kashipur", "Kichha", "Sitarganj"]
  },
  "West Bengal": {
    "Bankura": ["Bankura", "Bishnupur", "Sonamukhi", "Khatra"],
    "Birbhum": ["Suri", "Bolpur (Santiniketan)", "Rampurhat", "Sainthia"],
    "Darjeeling": ["Darjeeling", "Siliguri", "Kurseong", "Mirik"],
    "Hooghly": ["Chinsurah", "Serampore", "Chandannagar", "Arambagh", "Uttarpara"],
    "Howrah": ["Howrah", "Uluberia", "Bally", "Sankrail"],
    "Kolkata": ["Kolkata", "Salt Lake (Bidhannagar)", "New Town", "Behala", "Jadavpur"],
    "Murshidabad": ["Baharampur", "Lalbagh", "Jangipur", "Kandi"],
    "Nadia": ["Krishnanagar", "Kalyani", "Ranaghat", "Nabadwip"],
    "North 24 Parganas": ["Barasat", "Barrackpore", "Dum Dum", "Basirhat", "Bongaon"],
    "Paschim Bardhaman": ["Durgapur", "Asansol", "Raniganj", "Kulti"],
    "Purba Bardhaman": ["Bardhaman", "Kalna", "Katwa", "Memari"],
    "South 24 Parganas": ["Baruipur", "Diamond Harbour", "Canning", "Sonarpur"]
  },
  "Andaman & Nicobar Islands": {
    "Nicobar": ["Car Nicobar", "Campbell Bay"],
    "North & Middle Andaman": ["Mayabunder", "Diglipur", "Rangat"],
    "South Andaman": ["Sri Vijaya Puram (Port Blair)", "Ferrargunj", "Bambooflat"]
  },
  "Chandigarh": {
    "Chandigarh": ["Chandigarh", "Manimajra", "Dhanas"]
  },
  "Dadra & Nagar Haveli and Daman & Diu": {
    "Dadra & Nagar Haveli": ["Silvassa", "Amli", "Naroli"],
    "Daman": ["Daman", "Nani Daman", "Moti Daman"],
    "Diu": ["Diu", "Ghoghla"]
  },
  "Ladakh": {
    "Kargil": ["Kargil", "Drass", "Zanskar"],
    "Leh": ["Leh", "Nubra", "Khaltse"]
  },
  "Lakshadweep": {
    "Lakshadweep": ["Kavaratti", "Agatti", "Minicoy", "Amini"]
  }
};

document.addEventListener("DOMContentLoaded", () => {
  const stateInput = document.querySelector("#id_state");
  const districtInput = document.querySelector("#id_district");
  const cityInput = document.querySelector("#id_city");
  const stateList = document.querySelector("#state-options");
  const districtList = document.querySelector("#district-options");
  const cityList = document.querySelector("#city-options");

  if (!stateInput || !districtInput || !cityInput || !stateList || !districtList || !cityList) {
    return;
  }

  const stateNames = Object.keys(LOCATION_DATA).sort();

  function setOptions(datalistEl, values) {
    datalistEl.innerHTML = "";
    const unique = Array.from(new Set(values)).sort();
    unique.forEach((val) => {
      const opt = document.createElement("option");
      opt.value = val;
      datalistEl.appendChild(opt);
    });
  }

  function findMatchedKey(obj, rawValue) {
    const target = (rawValue || "").trim().toLowerCase();
    if (!target) return null;
    return Object.keys(obj).find((k) => k.toLowerCase() === target) || null;
  }

  function allDistricts() {
    const list = [];
    stateNames.forEach((st) => {
      list.push(...Object.keys(LOCATION_DATA[st]));
    });
    return list;
  }

  function allCities() {
    const list = [];
    stateNames.forEach((st) => {
      Object.values(LOCATION_DATA[st]).forEach((cities) => list.push(...cities));
    });
    return list;
  }

  function refreshDistricts() {
    const matchedState = findMatchedKey(LOCATION_DATA, stateInput.value);
    if (matchedState) {
      setOptions(districtList, Object.keys(LOCATION_DATA[matchedState]));
    } else {
      setOptions(districtList, allDistricts());
    }
  }

  function refreshCities() {
    const matchedState = findMatchedKey(LOCATION_DATA, stateInput.value);
    if (matchedState) {
      const districtsObj = LOCATION_DATA[matchedState];
      const matchedDistrict = findMatchedKey(districtsObj, districtInput.value);
      if (matchedDistrict) {
        setOptions(cityList, districtsObj[matchedDistrict]);
        return;
      }
      const stateCities = [];
      Object.values(districtsObj).forEach((cities) => stateCities.push(...cities));
      setOptions(cityList, stateCities);
      return;
    }

    const districtTarget = (districtInput.value || "").trim().toLowerCase();
    if (districtTarget) {
      const matchedCities = [];
      stateNames.forEach((st) => {
        const matchedDistrict = findMatchedKey(LOCATION_DATA[st], districtTarget);
        if (matchedDistrict) {
          matchedCities.push(...LOCATION_DATA[st][matchedDistrict]);
        }
      });
      if (matchedCities.length > 0) {
        setOptions(cityList, matchedCities);
        return;
      }
    }

    setOptions(cityList, allCities());
  }

  setOptions(stateList, stateNames);
  refreshDistricts();
  refreshCities();

  stateInput.addEventListener("input", () => {
    refreshDistricts();
    refreshCities();
  });

  stateInput.addEventListener("change", () => {
    refreshDistricts();
    refreshCities();
  });

  districtInput.addEventListener("input", refreshCities);
  districtInput.addEventListener("change", refreshCities);
});
