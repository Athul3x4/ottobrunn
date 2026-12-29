"""All site content. Edit here, then run: python3 tools/build.py"""
CHECKED = "28 December 2026"
WASTE = "https://athul3x4.github.io/abfall-calendar/"
O = "85521 Ottobrunn"
LRA = "https://www.landkreis-muenchen.de/buergerservice/dienstleistung/"
OTT = "https://www.ottobrunn.de/"

# --- Newcomer guide: (id, emoji, title, [points as HTML]) ---
GUIDE = [
("registration", "📝", "Register your address (Anmeldung)", [
  "Do this within <b>two weeks</b> of moving in. Most other steps need it.",
  "Bring passports or ID for everyone moving in, and the <b>Wohnungsgeberbestätigung</b>, a form your landlord signs.",
  f'Book a slot at the residents’ office: <a href="{OTT}online-rathaus/online-erledigen/online-terminvereinbarung">online appointments</a>. Slots open four weeks ahead.',
  'Town hall: Rathausplatz 1. Mon–Fri 8:00–12:00, Thu also 14:00–18:00. Residents’ office: <a href="tel:+498960808506">089 60808-506</a>.',
  "Keep the confirmation safe. Your tax ID then arrives by post."]),
("permits", "🛂", "Residence permits", [
  "Ottobrunn belongs to the <b>district of Munich</b>, not the city. Your office is the <b>Landratsamt München</b>, not the city’s KVR on Ruppertstraße.",
  "Register your address first. Then send your application, and the office gives you an appointment.",
  f'Permits for work, study and family can be requested online: <a href="{LRA}aufenthaltstitel-fuer-nicht-eu-buerger/">residence permits for non-EU citizens</a>.',
  'Phone: <a href="tel:+498962211400">089 6221-1400</a>, Mon–Wed 13:00–15:00. Pick-up address: Ludmillastraße 26, 81543 München.',
  "For an EU Blue Card, have your passport, contract, degree, salary details and a photo ready.",
  "Passport matters are handled by your own country’s consulate. Many are in Munich."]),
("health", "🩺", "Health insurance and doctors", [
  "Health insurance is compulsory. You need it from day one, and you show your card at every practice.",
  "Choose a <b>Hausarzt</b> (family doctor) early. They treat common illnesses, write prescriptions and refer you to specialists.",
  'See the <a href="#doctors">list of doctors in Ottobrunn</a>, sorted by specialty. When you call, ask whether they accept new patients and your type of insurance.',
  "<b>112</b> is for life-threatening emergencies. <b>116 117</b> is for urgent problems when practices are closed."]),
("driving", "🚗", "Driving licence", [
  "A licence from the EU or EEA stays valid here.",
  "Any other licence is normally valid for <b>six months</b> after you move to Germany. Driving on it after that is a criminal offence.",
  "Some countries are on a list with few or no tests. Everyone else takes the theory and practical tests.",
  "Allow <b>at least 12 weeks</b> for processing. The office suggests applying about six months ahead.",
  f'Your office is the Landratsamt’s Führerscheinstelle, Graf-zu-Castell-Straße 1, 81829 München: <a href="{LRA}auslaendische-fahrerlaubnis-umschreiben/">documents, fees and booking</a>. From 11 January 2027 you can visit only with an appointment.']),
("home-search", "🏠", "Finding a home", [
  "<b>Kaltmiete</b> is the base rent. <b>Warmmiete</b> includes running costs. <b>Nebenkosten</b> are those running costs. <b>Kaution</b> is the deposit.",
  "<b>WG</b> is a shared flat. <b>EBK</b> means a fitted kitchen is included. Many flats have none. <b>Kündigungsfrist</b> is the notice period.",
  'Search on <a href="https://www.immobilienscout24.de/">ImmobilienScout24</a> and <a href="https://www.wg-gesucht.de/">WG-Gesucht</a>.',
  "Never pay a deposit before you have seen the flat and signed a contract.",
  "Note meter readings and any damage in writing on the day you get the keys."]),
("children", "👨‍👩‍👧", "Childcare and schools", [
  f'<b>Coming up:</b> registration for the childcare year 2027/28 runs from <b>11 January to 31 March 2027</b>. It covers crèche, kindergarten, after-school care and lunchtime care: <a href="{OTT}bildung-soziales/betreuung-schule/anmeldung-kinderbetreuung">register online</a>.',
  "You need a BayernID account to send the form, so set one up early.",
  "Moving here mid-year? You can still report that you need a place. Call the town hall.",
  "Children attend the primary school (Grundschule) for their address. After that come Mittelschule, Realschule or Gymnasium."]),
("money", "💶", "Bank, insurance and pension", [
  "Open a current account (Girokonto) early. Employers and landlords ask for the IBAN.",
  "Personal liability insurance (Privathaftpflicht) is optional, but most people here have it. It covers damage you cause to others.",
  "Every household pays the broadcasting fee (Rundfunkbeitrag). The letter is genuine, but one payment per home is enough.",
  "Sending money abroad? Compare what arrives after fees and the exchange rate.",
  'Germany has social security agreements with many countries. Ask <a href="https://www.deutsche-rentenversicherung.de/">Deutsche Rentenversicherung</a> about yours.']),
("transport", "🚆", "Getting around", [
  "The <b>S5</b> links Ottobrunn station with Munich: Ostbahnhof, Marienplatz and Pasing one way, Aying and Kreuzstraße the other.",
  'Check times and tickets with <a href="https://www.mvv-muenchen.de/">MVV</a>. Building works are common, so look before you travel.',
  "The Deutschlandticket is valid on the S-Bahn, U-Bahn, trams and buses."]),
("rules", "🔇", "Quiet hours, Sundays and waste", [
  "Noisy house and garden work is allowed <b>Mon–Sat 8:00–12:00 and 14:00–19:00</b>. Not on Sundays.",
  "Night rest is <b>22:00–7:00</b>. Your house rules may be stricter.",
  "Most shops close on Sundays and public holidays.",
  f'Bin days depend on your street: <a href="{WASTE}">check the waste calendar</a>. Yellow bags are collected every two weeks.',
  "Recycling centre (Wertstoffhof): Haidgraben 1. Mon–Thu 7:00–19:00, Fri 7:00–12:00.",
  "Many bottles and cans carry a deposit (Pfand). Return them at the supermarket."]),
("german", "💬", "Useful German", [
  "<b>Termin</b> appointment · <b>Anmeldung</b> registration · <b>Ausweis</b> ID · <b>Reisepass</b> passport",
  "<b>Apotheke</b> pharmacy · <b>Rezept</b> prescription · <b>Überweisung</b> referral or bank transfer",
  "<b>Sprechen Sie Englisch?</b> Do you speak English? · <b>Vielen Dank!</b> Thank you!",
  "<b>Nehmen Sie neue Patienten auf?</b> Do you accept new patients?",
  "People here say <b>Servus</b> or <b>Grüß Gott</b> for hello.",
  'Courses: <a href="https://www.vhs-suedost.de">vhs SüdOst</a>, Haidgraben 1c.']),
]

CHECKLIST = [
 ("Get the landlord’s form (Wohnungsgeberbestätigung)", "Before you move in"),
 ("Book a town hall appointment and register", "Within 14 days"),
 ("Sort out health insurance", "First days"),
 ("Open a bank account", "First weeks"),
 ("Apply for your residence permit, if you need one", "After registering"),
 ("Find a family doctor", "First month"),
 ("Look up your bin days", "First month"),
 ("Check how long your driving licence is valid", "First month"),
]

# --- Listings: (name, address, phone, website, note) ---
def P(name, street, phone="", web="", note="", town=O):
    return (name, f"{street}, {town}", phone, web, note)

DOCTORS = [
("gp", "🩺", "Family doctors (Hausarzt)", "Allgemeinmedizin, Innere Medizin", [
  P("Dr. M. Akyol, Dr. Birgit Potyka", "Karl-Stieler-Str. 6", "089 603803"),
  P("Dr. Szilvia Albers", "Putzbrunner Str. 29", "089 6099169"),
  P("Dr. Andrea Dornaus", "Margreider Platz 4", "089 6106676", "https://praxis-dornaus.de", "Also acupuncture and chirotherapy"),
  P("Dr. Isabel Fechner, Dr. Bernhard Geier", "Rosenheimer Landstr. 75", "089 6091074", "http://arztpraxis-ottobrunn-fechner-geier.de/", "Also internal and sports medicine"),
  P("Praxis Dr. Frye", "Zaunkönigstr. 36", "089 6094111", "https://www.praxis-dr-frye.de/"),
  P("Dr. Oliver Henrich", "Karl-Stieler-Str. 6", "089 6010333"),
  P("Sascha Herrmann, Dr. Dieter Ruland", "Roseggerstr. 34", "089 603011"),
  P("Internistische Hausarztpraxis, Dr. Maresa Schicker", "Naupliaallee 8", "089 6097066"),
  P("Dr. Kajetan Kramer", "Putzbrunner Str. 87", "089 6061111"),
  P("Dr. Ingrid Kramer-Zilz, Dr. Christian Zilz", "Ganghoferstr. 7", "089 6090833", "", "Also occupational medicine"),
  P("Drs. Oversohl", "Rosenheimer Landstr. 70", "089 6095333", "", "Family, internal and heart medicine"),
  P("Dr. Tanja Poenitsch", "Robert-Koch-Str. 6", "089 6094821"),
  P("Dr. Edmund Schmidt", "Hubertusstr. 2", "089 62987120"),
  P("Dr. Spiekermann-Krebs", "Ottostr. 47", "089 6097897"),
  P("Dr. Roman Steinhuber", "Am Brunneck 10", "089 605156"),
  P("Dr. Martin Zeuner", "Ottostr. 29", "089 6090266"),
]),
("children-doctors", "🧸", "Children’s doctors", "Kinder- und Jugendmedizin", [
  P("Dr. Sabine Böhm-Vogt", "Rosenheimer Landstr. 72", "089 60914160"),
  P("Dr. Rainer Gillessen", "Rosenheimer Landstr. 107", "089 6091777"),
  P("Kinderarztpraxis am Brunneck", "Am Brunneck 10", "089 602224"),
  P("Kinderarztpraxis Gartenstraße", "Gartenstr. 20c", "089 414245315"),
]),
("gyn", "🤰", "Women’s health", "Frauenheilkunde und Geburtshilfe", [
  P("Frauenarztpraxis Ottobrunn", "Naupliaallee 8", "089 6099088"),
  P("Dr. Khorsand", "Friedrich-Ebert-Platz 2", "089 6091367"),
  P("Dr. Rita Söltl-Biess, Ilka Straßburger-Lochow", "Ottostr. 4", "089 6093141", "http://www.frauenaerztin-ottobrunn.de/"),
  P("Dr. Zwerenz", "Rosenheimer Landstr. 46", "089 6093637"),
]),
("dentist", "🦷", "Dentists", "Zahnärzte", [
  P("Dr. Dr. Frederic Bachmann", "Putzbrunner Str. 68", "089 377999333"),
  P("Dr. Florian Bremer", "Ottostr. 80", "089 6090909", "http://www.dr-florian-bremer.de/", "English spoken"),
  P("Drs. Engels", "Putzbrunner Str. 87", "089 6010073", "http://www.zahnarzt-engels.de"),
  P("Stefan Ertl, Dr. Anton Schuderer", "Rosenheimer Landstr. 75b", "089 60853717", "http://www.zahnarzt-ottobrunn.eu"),
  P("Dr. Dr. Eulitz, Dr. Wolfertz", "Ottostr. 55a", "089 66086363", "https://www.zahnarzt-ottobrunn.de/"),
  P("Dr. Kottke", "Rosenheimer Landstr. 107", "089 6096767", "https://www.za-ottobrunn.de/"),
  P("Dr. Jörn Pfafferott", "Rosenheimer Landstr. 103", "089 60850570"),
  P("Dr. Walther Stabel", "Putzbrunner Str. 36", "089 6092614", "", "Some listings show 089 6092624"),
  P("Zahnarztpraxis am Maibaum", "Putzbrunner Str. 26", "089 6093646"),
  P("Zahnarztpraxis am Rathaus", "Rathausstr. 14", "089 6091619"),
  P("Zahnarztpraxis Unter den Lauben", "Unter den Lauben 6", "089 6097475"),
  P("Zahnquartier Ottobrunn MVZ, Dr. Volker Müller", "Roseggerstr. 34", "089 604443"),
]),
("kids-dentist", "😁", "Children’s dentist and braces", "Kinderzahnarzt, Kieferorthopädie", [
  P("Milchzahn & Co., Dr. Marisa Grötsch", "Ottostr. 8", "089 23238591", "http://www.milchzahn-co.de", "Dentist for children and teenagers"),
  P("Dr. Steffi Bössner", "Roseggerstr. 53", "089 68890608", "http://www.kfo-boessner.de", "Orthodontist"),
  P("Dr. Florian Meereis", "Rosenheimer Landstr. 87", "089 60850560", "", "Orthodontist"),
]),
("oral-surgery", "😷", "Oral and facial surgery", "Mund-Kiefer-Gesichtschirurgie", [
  P("Dr. Dr. Georg Hägler", "Alte Landstr. 25", "089 45666540"),
]),
("eyes", "👁️", "Eye doctors", "Augenheilkunde", [
  P("Augenarztpraxis Ottobrunn, Dr. Höfling, Dr. Stahl", "Alte Landstr. 25", "089 6093950", "https://www.augenarzt-ottobrunn.de/", "Also children’s eye care"),
  P("Dr. Florian Gerlach", "Johann-Sebastian-Bach-Str. 40", "089 6099377", "https://www.augenarzt-gerlach.de/"),
  P("Dr. S. Riethmayer", "Ottostr. 7", "089 6097899"),
]),
("ent", "👂", "Ear, nose and throat", "HNO", [
  P("Prof. Dr. Bas and colleagues", "Haidgraben 2", "089 6096524"),
]),
("skin", "🧴", "Skin", "Dermatologie", [
  P("Hautarztpraxis im Ärztehaus Ottostraße, Sabrina Brandl", "Ottostr. 47", "089 6090222"),
]),
("heart", "❤️", "Heart", "Kardiologie", [
  P("Dr. Nico Oversohl", "Rosenheimer Landstr. 70", "089 6095333"),
]),
("ortho", "🦴", "Bones and joints", "Orthopädie, Unfallchirurgie", [
  P("Orthobrunn, Dr. Boris Kornetzky", "Naupliaallee 8", "089 6097064"),
  P("OrthoSportiv Ottobrunn", "Hubertusstr. 2", "089 6095142"),
  P("Orthopraxis Zücker", "Alte Landstr. 25", "", "", "No phone number published"),
]),
("surgery", "🏥", "Surgery", "Chirurgie", [
  P("Dr. Oliver Bunz", "Ottostr. 47", "089 6084400"),
  P("MVZ Ottobrunn, Dr. Ralph Heemken", "Rosenheimer Landstr. 129a", "089 6087520", "http://www.chirurgie-ottobrunn.de/", "English and French spoken"),
]),
("neuro", "🧠", "Nerves", "Neurologie", [
  P("Dr. Sabine Hörer", "Putzbrunner Str. 34", "089 95956730"),
  P("Dr. Harald Kissel", "Ottostr. 47", "089 6091478", "", "Also psychiatry"),
  P("Jenan Kouri", "Robert-Koch-Str. 22", "089 6094484"),
]),
("mental", "💚", "Mental health", "Psychiatrie, Psychotherapie", [
  P("Walburga Bittner", "Kaulbachstr. 3", "089 6018554", "", "Therapist for children, couples and families"),
  P("Dr. Kristina Helo", "Ottostr. 86a", "089 55924649"),
  P("Dr. Harald Kissel", "Ottostr. 47", "089 6091478"),
  P("Dr. Barbara Murken", "Ludwig-Thoma-Str. 13", "089 604151"),
  P("Psyche Transparent", "Putzbrunner Str. 114a", "089 40267932"),
]),
("urology", "💧", "Urology", "Urologie", [
  P("Urologie Ottobrunn", "Ottostr. 8", "089 6091444"),
]),
("radiology", "🩻", "X-ray and scans", "Radiologie", [
  P("Radiologie Ottobrunn MVZ", "Haidgraben 2", "089 6659090"),
]),
("pain", "🩹", "Pain therapy", "Schmerztherapie", [
  P("Schmerztherapie Ottobrunn", "Putzbrunner Str. 36", "089 36038339"),
]),
("private", "🌿", "Private, holistic and occupational medicine", "Often not covered by public insurance, so ask about costs first", [
  P("Doc Osteo, private practice", "Ludwig-Thoma-Str. 26", "089 72949555", "", "Osteopathy"),
  P("Dr. Astrid Jänker, private practice", "Ottostr. 52", "089 61180710", "", "Internal medicine"),
  P("Dr. Susanne Jenke, private practice", "Promenadestr. 6", "089 66009634", "", "General medicine"),
  P("Dr. Francesca Pflüger", "Ottostr. 69a", "089 66594000", "", "Holistic medicine"),
  P("Drs. von Pigenot", "Pestalozzistr. 23", "089 6118345", "http://www.gemeinschaftspraxis.de", "Homeopathy, adults and children"),
  P("Praxis & Institut Ottobrunn", "Roseggerstr. 53", "089 12475377", "", "General medicine"),
  P("Dr. Marion Richter, private practice", "Naupliaallee 8", "01590 1185586", "", "Osteopathy"),
  P("Dr. Maximilian Wiesholler", "Goethestr. 27", "089 60666805", "", "Occupational medicine"),
]),
("pharmacy", "💊", "Pharmacies", "Apotheken", [
  P("Apotheke am Bahnhof", "Roseggerstr. 34", "089 6015923"),
  P("Apotheke am Rathaus", "Naupliaallee 8", "089 62987140"),
  P("Brunnen-Apotheke", "Ottostr. 5", "089 6091280"),
  P("Palmen-Apotheke", "Ottostr. 47", "089 6090220"),
  P("St. Otto Apotheke", "Rosenheimer Landstr. 53", "089 62998888"),
  P("Tannen-Apotheke", "Ottostr. 80", "089 6099644"),
]),
]

VETS = [
  P("Dr. Carmen Angeli", "Schwalbenstr. 21", "089 54042277", "https://tierarzt-ottobrunn.de/"),
  P("Kleintierpraxis Dr. Mejstrik, Dr. Ballauf", "Edelweißstr. 11", "089 6096100", "https://www.kleintierpraxis-ottobrunn.de/"),
  P("Kleintierpraxis Ottostraße", "Ottostr. 39", "089 41874290", "", "Listed as Stefan Kuscha, or Dr. Brandl-Khosravi"),
  P("Dr. Strahlhuber, Dr. Strobl", "Friedrich-Ebert-Str. 18", "089 6084215", "http://www.tierarztpraxis-ottobrunn.de/", "English spoken"),
  P("Dr. Marion Ettl, mobile vet", "Friedenstr. 12", "0162 2637968", "", "Also natural remedies"),
  P("Dr. Christine Schaller", "Hirtenstr. 12", "0176 97317303", "", "Behaviour therapy and dog training"),
]
DOGHELP = [
  P("DOGS Life Balance", "Hohenbrunner Str. 69", "0178 2665137", "https://dogslifebalance.de", "Dog school", "85521 Riemerling"),
  P("dogrocker", "Finkenstr. 7a", "0170 7036505", "", "Dog school"),
  P("Hund und Handwerk", "Notinger Weg 34", "", "https://www.hundundhandwerk.de/", "Grooming, including first visits for puppies", "Riemerling"),
  P("Tierheim München", "Brukenthalstr. 6", "089 92100088", "https://tierschutzverein-muenchen.de/", "Animal shelter", "81829 München"),
]

DOGS = [
("dog-1", "Ask your landlord first", [
  "Get permission <b>in writing</b>. Check your rental contract and the house rules too.",
  "The Munich shelter asks to see your landlord’s written permission before it places a dog with you."]),
("dog-2", "Check the breed rules", [
  "Bavaria lists certain breeds as <b>Kampfhunde</b>. The rules also cover crossbreeds.",
  "<b>Category 1 needs a permit, which is rarely given:</b> Pit Bull, Bandog, American Staffordshire Terrier, Staffordshire Bull Terrier, Tosa Inu.",
  "<b>Category 2 needs an expert’s report</b> to get a certificate (Negativzeugnis): Alano, American Bulldog, Bullmastiff, Bull Terrier, Cane Corso, Dogo Argentino, Dogue de Bordeaux, Fila Brasileiro, Mastiff, Mastín Español, Mastino Napoletano, Dogo Canario, Perro de Presa Mallorquín, Rottweiler.",
  'Ask before you commit to a dog: <a href="mailto:ordnungsamt@ottobrunn.de">ordnungsamt@ottobrunn.de</a>, <a href="tel:+498960808505">089 60808-505</a>.']),
("dog-3", "Find your dog", [
  "<b>Shelter:</b> at Tierheim München you talk to the staff, meet the dog several times and may get a home visit. Then you sign a contract and pay a fee.",
  "<b>Breeder:</b> visit in person, see the puppy with its mother, and ask for the vaccination record and a written contract.",
  "Avoid online offers with a handover in a car park. Illegally traded puppies are often too young and ill."]),
("dog-4", "Bringing a dog from abroad", [
  "<b>From an EU country:</b> microchip, valid rabies vaccination and EU pet passport.",
  "<b>From outside the EU:</b> microchip, rabies vaccination and an official health certificate. Enter through an approved entry point and report to customs.",
  "<b>Many non-EU countries also need a rabies blood test.</b> The sample is taken at least 30 days after vaccination and at least 3 months before entry, so start early.",
  "Pit Bull, American Staffordshire, Staffordshire Bull and Bull Terriers and their crossbreeds may not be brought into Germany. Narrow exceptions exist.",
  'Rules changed in April 2026. Check the <a href="https://www.bmleh.de/DE/themen/tiere/haus-und-zootiere/reisen-hunde-katzen-frettchen.html">ministry’s current page</a> before you book.']),
("dog-5", "Register for dog tax", [
  "Register every dog over four months old <b>straight away</b>. State the breed, age, sex and the date you got it.",
  '<table><caption class="sr-only">Dog tax per year</caption><tr><th scope="row">First dog</th><td>€70</td></tr><tr><th scope="row">Second dog</th><td>€95</td></tr><tr><th scope="row">Each further dog</th><td>€120</td></tr><tr><th scope="row">Kampfhund</th><td>€1,000</td></tr></table>',
  "A listed breed with a Negativzeugnis costs €70. Guide and assistance dogs can be exempt if you apply.",
  "The tax is due on 15 January each year. If you already paid this year in another German town, that is credited.",
  "Your dog must wear the tax tag outside your home. A replacement costs €5.",
  f'<a href="{OTT}fileadmin/Dateien/Formulare/Forumulare_Kaemmerei_Hundesteuer_Anmeldung_0222.pdf">Registration form (PDF)</a> · <a href="{OTT}fileadmin/Dateien/Ortsrecht/Ortsrecht_Hundesteuersatzung.pdf">Bylaw (PDF)</a> · <a href="tel:+498960808514">089 60808-514</a> · <a href="mailto:kaemmerei@ottobrunn.de">kaemmerei@ottobrunn.de</a>']),
("dog-6", "Insurance, vet and training", [
  "Take out <b>dog liability insurance</b> (Hundehaftpflicht). You are liable for damage your dog causes, and normal liability insurance often excludes dogs.",
  "Book a first vet visit, and register the microchip with a pet register such as TASSO so a lost dog can be traced.",
  "A puppy or beginner course helps you learn local dog manners. Ask whether they teach in English."]),
("dog-7", "Out and about", [
  "Always clean up. Leaving dog mess in public can lead to a fine. Bags go in the residual waste bin (Restmüll).",
  "All dogs must be on a lead in the Landschaftspark Hachinger Tal.",
  "The town can order a lead or muzzle for a dog that is a danger. Follow the signs in parks and near playgrounds.",
  "Before you use the S-Bahn, check the MVV rules on tickets, leads and muzzles."]),
]

HW = "https://www.hagebaumarkt-muenchen.de/maerkte-events/"
DIRECTORY = [
("stores", "🔨", "Hardware and DIY stores", "Nearest first. All are closed on Sundays.", [
  P("Werkmarkt Rettenberger", "Alte Landstr. 1", "089 60860294", "", "In Ottobrunn. Mon–Fri 8:00–19:00, ask about Saturday"),
  P("Sittenauer Baustoffe", "Putzbrunner Str. 16a", "089 6093176", "https://www.sittenauer-baustoffe.de", "In Ottobrunn. Building materials. Mon–Fri 7:00–12:00 and 13:00–17:00, Sat 8:00–12:00"),
  P("Bremsen- und Schraubenzentrale Demmel", "Siemensstr. 2b", "089 6093327", "", "In Ottobrunn. Screws and car parts"),
  P("hagebaumarkt Brunnthal", "Zusestr. 2", "089 66561590", HW+"brunnthal/mn_27238", "About 3 km. Mon–Sat 8:00–20:00. Garden centre, wood cutting, key copying, machine and trailer hire", "85649 Brunnthal"),
  P("hagebaumarkt Unterhaching", "Grünwalder Weg 33", "089 92333450", HW+"unterhaching/mn_27249", "About 5 km. Mon–Sat 8:00–20:00. Garden centre", "82008 Unterhaching"),
  P("Gartencenter Seebauer", "Ottobrunner Str. 61", "", "", "About 5 km. Garden centre", "81737 München"),
  P("hagebaumarkt München-Ost", "Wasserburger Landstr. 133", "089 5480255", HW+"muenchen-ost-wasserburger-landstrasse/mn_27237", "About 6 km. Mon–Sat 8:30–18:00", "81827 München"),
  P("OBI Trudering", "Schwablhofstr. 6", "", "", "About 6 km", "81827 München"),
  P("hagebaumarkt Haar", "Münchener Str. 18", "089 995295240", HW+"haar/mn_27245", "About 7 km. Mon–Sat 8:00–20:00. Garden centre", "85540 Haar"),
  P("OBI Daglfing", "Riemer Str. 199", "089 20060940", "", "About 8 km", "81929 München"),
]),
("community", "🌍", "International groups", "Open to all nationalities", [
  ("InterNations Munich", "Expat network with regular events", "", "https://www.meetup.com/internations-munich-expat-community/", ""),
  ("München International Meetup Group", "Meet-ups for expats and locals", "", "https://www.meetup.com/munchen-international-meetup-group/", ""),
  ("Munich International Women’s Club", "Social club for English-speaking women", "", "https://miwc.wildapricot.org", ""),
]),
("associations", "🪔", "Indian associations in Munich", "Culture, language and festivals", [
  ("Kerala Samajam Munich e.V.", "Malayalam community", "", "https://keralasamajammunich.de/", "Onam, Easter-Eid-Vishu and Christmas"),
  ("Samskara Germany e.V.", "Progressive cultural association", "", "https://samskara-germany.de/", "Music, chenda, book, film and photography clubs"),
  ("Bihar and Jharkhand Fraternity Munich", "Bihar and Jharkhand community", "", "mailto:connect@bjfm.eu", ""),
  ("GDIZ, Gesellschaft für Deutsch-Indische Zusammenarbeit", "Indo-German cooperation and business", "", "https://www.gdiz.de/", ""),
  ("Hindi Parivaar Munich e.V.", "Hindi community", "", "mailto:hindiparivaarmunich@gmail.com", ""),
  ("Indien-Institut e.V. München", "Lectures, concerts and cultural exchange", "089 980284", "https://www.indien-institut.de/", "Founded in 1929"),
  ("Indo-German Cultural Association (IGCA) e.V.", "Festivals and social events", "", "https://igcamunich.de/", "Durga Puja, Diwali and Holi"),
  ("Maharashtra Mandal Munich e.V.", "Marathi community", "", "https://mmmunich.com/", "Ganeshotsav and Maharashtra Day"),
  ("Mana Telugu Association (MATA)", "Telugu community", "", "https://www.matagermany.com/", "Telugu classes and Diwali"),
  ("München Tamil Sangam e.V.", "Tamil community", "", "https://muenchentamilsangam.org/", "Tamil classes and library"),
  ("Munich Gujarati Samaj e.V.", "Gujarati community", "", "https://mgs-ev.com/", ""),
  ("Munich Indian Students’ Association (MISA)", "Student community", "", "mailto:munichisa.students@gmail.com", ""),
  ("Munich Kannadigaru e.V.", "Kannada community", "", "https://munichkannadigaru.org/", "Kannada classes and Ugadi"),
  ("Odia Samaj Munich e.V.", "Odia community", "", "https://odiasamajmunich.com/", "Utkala Dibasa"),
  ("Sampriti München e.V.", "Bengali community", "", "https://www.sampritimunich.org/", "Durga Puja"),
  ("Sirigannadakoota Munich e.V.", "Kannada community", "", "https://kannadigaru.de/sirigannadakoota/", "Kannada Rajyotsava and monthly meet-ups"),
  ("UP Families in Munich e.V.", "Uttar Pradesh community", "", "mailto:upfamilies@gmail.com", ""),
]),
("clubs", "🤝", "Clubs (Vereine)", "One of the best ways to meet people. Ask about trial sessions.", [
  ("Munich Cyclists & Hikers", "Trips and plans for cycling and hiking around Munich", "", "https://ottobrunn.in/mch/", ""),
  ("TSV Ottobrunn", "Football, handball, basketball, judo, karate, athletics, gymnastics and more", "", "https://www.tsvottobrunn.de/", ""),
  ("Schwimmverein Ottobrunn", "Swimming", "", "https://svottobrunn.wordpress.com", ""),
  ("TSV Neubiberg-Ottobrunn Tennis", "Jahnstr. 12", "", "https://tennis.tsv-neubiberg.de/", ""),
  ("Schützenzunft Ottobrunn", "Traditional shooting club", "", "http://www.schuetzenzunft-ottobrunn.de/", ""),
  ("Ballettschule Ottobrunn", "Ballet and dance classes", "", "https://www.ballettschule-ottobrunn.de", ""),
  ("Hospizkreis Ottobrunn", "Hospice support and volunteering", "", "https://www.hospizkreis-ottobrunn.de/", ""),
  ("All clubs and associations", "The town’s full list", "", OTT+"ottobrunn-erleben/freizeit/vereine-verbaende", ""),
]),
("culture", "🎭", "Culture and learning", "", [
  ("Wolf-Ferrari-Haus", "Concerts, theatre and events at Rathausplatz", "089 60808302", "https://www.wfh-ottobrunn.de", ""),
  ("Town library", "Rathausplatz 2", "", "https://webopac.winbiap.de/ottobrunn/index.aspx", "Catalogue online"),
  ("vhs SüdOst", "Haidgraben 1c", "", "https://www.vhs-suedost.de", "Courses for all ages, including German"),
]),
("links", "🏛️", "Offices and services", "", [
  ("Gemeinde Ottobrunn", "Rathausplatz 1, 85521 Ottobrunn", "089 608080", OTT, "The official town website"),
  ("Landratsamt München", "Mariahilfplatz 17, 81541 München", "089 62210", "https://www.landkreis-muenchen.de/", "District office"),
  ("Recycling centre (Wertstoffhof)", "Haidgraben 1, 85521 Ottobrunn", "089 6080910", "", "Mon–Thu 7:00–19:00, Fri 7:00–12:00"),
  ("Official waste information", "Calendars and fees", "", OTT+"entsorgung-wirtschaft-mobilitaet-umwelt/ver-und-entsorgung/abfallentsorgung", ""),
  ("MVV public transport", "Times, tickets and maps", "", "https://www.mvv-muenchen.de/", ""),
]),
]
