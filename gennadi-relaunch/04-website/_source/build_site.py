#!/usr/bin/env python3
"""Generate index.html (EN), el.html, de.html from one template."""
import json, sys, pathlib

OUT = pathlib.Path(sys.argv[1])
NAME = "Gennadi Seaside · Adults Only"
DOMAIN = "https://[DOMAIN]"
FILES = {"en": "index.html", "el": "el.html", "de": "de.html"}

T = {
"en": dict(
  title=f"{NAME} | Adults-only B&B hotel in Gennadi, South Rhodes · Opening May 2027",
  desc="A quiet, adults-only bed & breakfast hotel 100 m from the sea in Gennadi, South Rhodes. Opening May 2027. Early Booking −20% until 31 January 2027.",
  og_locale="en_GB", skip="Skip to content",
  nav=["Concept","Rooms","Location","Early Booking","FAQ"], book="Book",
  eyebrow="Opening May 2027 · Adults only · Gennadi, South Rhodes",
  h1="The quiet side of Rhodes, for grown-ups.",
  lede="A bed & breakfast hotel 100 metres from the sea, with calm pools, a long local breakfast and the village of Gennadi a short walk away.",
  cta1="Book Early Booking −20%", cta2="Ask us a question",
  badges=["Adults only 16+","Bed & breakfast","Sea 100 m","Opening May 2027"],
  ph_hero="Drone: beach & pools at golden hour",
  concept_h="A slower kind of Rhodes holiday",
  concept_intro="We are reopening under new management with a new idea: no buffets to queue for, no noise at the pool. Just space, sea and good mornings.",
  features=[("Adults only","Guests from 16 years. Quiet pools and sunbeds, all day."),
            ("Local breakfast","Rhodian honey, cheeses, eggs your way, fruit and Greek coffee, served unhurried."),
            ("Sea in two minutes","A long pebble beach about 100 m from your room, rarely crowded."),
            ("Village life","Tavernas, bakery and cafés in Gennadi, a 10–15 minute walk.")],
  rooms_h="Rooms", rooms_intro="Renovated for 2027. Photos of the finished rooms will appear here in spring.",
  rooms=[("Double Room","For two. Garden or partial sea view.","Room: double, garden view"),
         ("Sea View Double","Wake up to the Aegean from your balcony.","Room: sea-view balcony"),
         ("Junior Suite","More space, a sitting area and the best views.","Room: junior suite interior")],
  loc_h="Where we are", loc_intro="Gennadi is on the south-east coast of Rhodes, away from the busy resorts but close to everything worth seeing.",
  dist=[("Rhodes Airport (RHO)","≈ 1 h 15 min by car"),("Lindos","≈ 25–30 min"),("Prasonisi","≈ 35–40 min"),("Gennadi village","10–15 min walk"),("Beach","≈ 100 m")],
  dist_note="Driving times are approximate and depend on traffic and season.",
  ph_loc="Map / aerial: Gennadi coastline",
  offer_eyebrow="Early Booking 2027", offer_until="until 31 January 2027",
  offer_points=["−20% on stays from May to October 2027","Bed & breakfast included","Free parking","Pay in advance, non-refundable rate also available"],
  offer_contact="Prefer to talk first?", email_l="Email", phone_l="Phone",
  offer_note="Terms and exact conditions are shown on the booking page.",
  faq_h="Questions", faq=[
   ("Is the hotel really adults only?","Yes. We welcome guests aged 16 and over. This keeps the hotel calm for everyone."),
   ("What is included in the price?","Your room and a full breakfast every morning. Lunch and dinner are easy to find in the village tavernas, a short walk away."),
   ("When do you open?","We open in May 2027 and stay open until the end of October 2027. The exact opening date will be announced on this page."),
   ("What is the cancellation policy?","Flexible rates can be cancelled free of charge up to [X] days before arrival. Early Booking non-refundable rates cannot be cancelled. The exact terms are shown before you pay."),
   ("Is there parking?","Yes, free parking on site."),
   ("Can you arrange an airport transfer?","We can book a private transfer for you on request, at an extra cost. A rental car is the easiest way to explore the south of Rhodes.")],
  foot_reg="Licence (ΜΗΤΕ)", foot_rights="All rights reserved.", foot_privacy="Privacy & cookies",
),
"el": dict(
  title=f"{NAME} | Ξενοδοχείο B&B μόνο για ενήλικες στο Γεννάδι Ρόδου · Άνοιγμα Μάιος 2027",
  desc="Ήσυχο ξενοδοχείο μόνο για ενήλικες με πρωινό, 100 μ. από τη θάλασσα, στο Γεννάδι της νότιας Ρόδου. Άνοιγμα Μάιος 2027. Early Booking −20% έως 31 Ιανουαρίου 2027.",
  og_locale="el_GR", skip="Μετάβαση στο περιεχόμενο",
  nav=["Η ιδέα","Δωμάτια","Τοποθεσία","Early Booking","Ερωτήσεις"], book="Κράτηση",
  eyebrow="Άνοιγμα Μάιος 2027 · Μόνο για ενήλικες · Γεννάδι, Νότια Ρόδος",
  h1="Η ήσυχη πλευρά της Ρόδου, για ενήλικες.",
  lede="Ξενοδοχείο με πρωινό, 100 μέτρα από τη θάλασσα, με ήρεμες πισίνες, πλούσιο τοπικό πρωινό και το χωριό Γεννάδι σε απόσταση περιπάτου.",
  cta1="Κράτηση Early Booking −20%", cta2="Στείλτε μας ερώτηση",
  badges=["Μόνο ενήλικες 16+","Διαμονή με πρωινό","Θάλασσα 100 μ.","Άνοιγμα Μάιος 2027"],
  ph_hero="Drone: παραλία και πισίνες το απόγευμα",
  concept_h="Διακοπές στη Ρόδο με άλλο ρυθμό",
  concept_intro="Ξανανοίγουμε με νέα διεύθυνση και νέα ιδέα: χωρίς ουρές στον μπουφέ, χωρίς φασαρία στην πισίνα. Χώρος, θάλασσα και καλά πρωινά.",
  features=[("Μόνο για ενήλικες","Επισκέπτες από 16 ετών. Ήσυχες πισίνες και ξαπλώστρες όλη μέρα."),
            ("Τοπικό πρωινό","Ροδίτικο μέλι, τυριά, αυγά όπως τα θέλετε, φρούτα και ελληνικός καφές, χωρίς βιασύνη."),
            ("Θάλασσα σε δύο λεπτά","Μεγάλη παραλία με βότσαλο περίπου 100 μ. από το δωμάτιό σας, σπάνια γεμάτη."),
            ("Ζωή στο χωριό","Ταβέρνες, φούρνος και καφέ στο Γεννάδι, 10–15 λεπτά με τα πόδια.")],
  rooms_h="Δωμάτια", rooms_intro="Ανακαινισμένα για το 2027. Φωτογραφίες των τελικών δωματίων θα ανέβουν εδώ την άνοιξη.",
  rooms=[("Δίκλινο","Για δύο. Θέα κήπο ή μερική θέα θάλασσα.","Δωμάτιο: δίκλινο, θέα κήπο"),
         ("Δίκλινο με θέα θάλασσα","Ξυπνήστε με το Αιγαίο από το μπαλκόνι σας.","Δωμάτιο: μπαλκόνι με θέα θάλασσα"),
         ("Junior Suite","Περισσότερος χώρος, καθιστικό και η καλύτερη θέα.","Δωμάτιο: εσωτερικό junior suite")],
  loc_h="Πού βρισκόμαστε", loc_intro="Το Γεννάδι βρίσκεται στη νοτιοανατολική ακτή της Ρόδου, μακριά από τα πολυσύχναστα θέρετρα αλλά κοντά σε ό,τι αξίζει να δείτε.",
  dist=[("Αεροδρόμιο Ρόδου (RHO)","≈ 1 ώρα 15 λεπτά με αυτοκίνητο"),("Λίνδος","≈ 25–30 λεπτά"),("Πρασονήσι","≈ 35–40 λεπτά"),("Χωριό Γεννάδι","10–15 λεπτά με τα πόδια"),("Παραλία","≈ 100 μ.")],
  dist_note="Οι χρόνοι οδήγησης είναι κατά προσέγγιση και εξαρτώνται από την κίνηση και την εποχή.",
  ph_loc="Χάρτης / αεροφωτογραφία: ακτή Γενναδίου",
  offer_eyebrow="Early Booking 2027", offer_until="έως 31 Ιανουαρίου 2027",
  offer_points=["−20% για διαμονές Μαΐου–Οκτωβρίου 2027","Πρωινό συμπεριλαμβάνεται","Δωρεάν στάθμευση","Διαθέσιμη και μη επιστρεπτέα τιμή με προπληρωμή"],
  offer_contact="Θέλετε να μιλήσουμε πρώτα;", email_l="Email", phone_l="Τηλέφωνο",
  offer_note="Οι ακριβείς όροι εμφανίζονται στη σελίδα κράτησης.",
  faq_h="Ερωτήσεις", faq=[
   ("Είναι το ξενοδοχείο μόνο για ενήλικες;","Ναι. Δεχόμαστε επισκέπτες από 16 ετών και άνω, ώστε το ξενοδοχείο να μένει ήσυχο για όλους."),
   ("Τι περιλαμβάνει η τιμή;","Το δωμάτιο και πλήρες πρωινό κάθε μέρα. Για μεσημεριανό και δείπνο υπάρχουν οι ταβέρνες του χωριού, λίγα λεπτά με τα πόδια."),
   ("Πότε ανοίγετε;","Ανοίγουμε τον Μάιο του 2027 και λειτουργούμε έως το τέλος Οκτωβρίου 2027. Η ακριβής ημερομηνία θα ανακοινωθεί σε αυτή τη σελίδα."),
   ("Ποια είναι η πολιτική ακύρωσης;","Οι ευέλικτες τιμές ακυρώνονται δωρεάν έως [X] ημέρες πριν την άφιξη. Οι μη επιστρεπτέες τιμές Early Booking δεν ακυρώνονται. Οι ακριβείς όροι εμφανίζονται πριν την πληρωμή."),
   ("Υπάρχει χώρος στάθμευσης;","Ναι, δωρεάν στάθμευση στο ξενοδοχείο."),
   ("Μπορείτε να κανονίσετε μεταφορά από το αεροδρόμιο;","Κατόπιν αιτήματος κλείνουμε ιδιωτική μεταφορά, με επιπλέον χρέωση. Με ενοικιαζόμενο αυτοκίνητο εξερευνάτε πιο εύκολα τη νότια Ρόδο.")],
  foot_reg="Αριθμός ΜΗΤΕ", foot_rights="Με επιφύλαξη παντός δικαιώματος.", foot_privacy="Απόρρητο & cookies",
),
"de": dict(
  title=f"{NAME} | Adults-only Hotel mit Frühstück in Gennadi, Südrhodos · Eröffnung Mai 2027",
  desc="Ruhiges Hotel nur für Erwachsene mit Frühstück, 100 m vom Meer in Gennadi, Südrhodos. Eröffnung Mai 2027. Frühbucher −20 % bis 31. Januar 2027.",
  og_locale="de_DE", skip="Zum Inhalt springen",
  nav=["Konzept","Zimmer","Lage","Frühbucher","FAQ"], book="Buchen",
  eyebrow="Eröffnung Mai 2027 · Nur für Erwachsene · Gennadi, Südrhodos",
  h1="Die ruhige Seite von Rhodos, für Erwachsene.",
  lede="Ein Hotel mit Frühstück, 100 Meter vom Meer, mit ruhigen Pools, einem ausgiebigen regionalen Frühstück und dem Dorf Gennadi nur einen kurzen Spaziergang entfernt.",
  cta1="Frühbucher −20 % buchen", cta2="Frage stellen",
  badges=["Nur Erwachsene ab 16","Übernachtung mit Frühstück","Meer 100 m","Eröffnung Mai 2027"],
  ph_hero="Drohne: Strand und Pools zur goldenen Stunde",
  concept_h="Rhodos-Urlaub in einem anderen Tempo",
  concept_intro="Wir eröffnen neu, mit neuem Management und neuer Idee: kein Anstehen am Buffet, kein Lärm am Pool. Nur Raum, Meer und gute Morgen.",
  features=[("Nur für Erwachsene","Gäste ab 16 Jahren. Ruhige Pools und Liegen, den ganzen Tag."),
            ("Regionales Frühstück","Honig aus Rhodos, Käse, Eier nach Wunsch, Obst und griechischer Kaffee, ganz ohne Eile."),
            ("Meer in zwei Minuten","Ein langer Kiesstrand rund 100 m von Ihrem Zimmer, selten überfüllt."),
            ("Dorfleben","Tavernen, Bäckerei und Cafés in Gennadi, 10–15 Minuten zu Fuß.")],
  rooms_h="Zimmer", rooms_intro="Renoviert für 2027. Fotos der fertigen Zimmer folgen hier im Frühjahr.",
  rooms=[("Doppelzimmer","Für zwei. Garten- oder seitlicher Meerblick.","Zimmer: Doppelzimmer, Gartenblick"),
         ("Doppelzimmer Meerblick","Mit Blick auf die Ägäis vom eigenen Balkon.","Zimmer: Balkon mit Meerblick"),
         ("Junior Suite","Mehr Platz, Sitzbereich und die beste Aussicht.","Zimmer: Junior Suite innen")],
  loc_h="Wo wir sind", loc_intro="Gennadi liegt an der Südostküste von Rhodos, abseits der belebten Urlaubsorte und doch nah an allem Sehenswerten.",
  dist=[("Flughafen Rhodos (RHO)","≈ 1 Std. 15 Min. mit dem Auto"),("Lindos","≈ 25–30 Min."),("Prasonisi","≈ 35–40 Min."),("Dorf Gennadi","10–15 Min. zu Fuß"),("Strand","≈ 100 m")],
  dist_note="Fahrzeiten sind ungefähre Angaben und hängen von Verkehr und Saison ab.",
  ph_loc="Karte / Luftbild: Küste von Gennadi",
  offer_eyebrow="Frühbucher 2027", offer_until="bis 31. Januar 2027",
  offer_points=["−20 % auf Aufenthalte Mai bis Oktober 2027","Frühstück inklusive","Kostenlose Parkplätze","Auch als nicht erstattbarer Vorauszahlungstarif"],
  offer_contact="Lieber zuerst sprechen?", email_l="E-Mail", phone_l="Telefon",
  offer_note="Die genauen Bedingungen sehen Sie auf der Buchungsseite.",
  faq_h="Fragen", faq=[
   ("Ist das Hotel wirklich nur für Erwachsene?","Ja. Wir begrüßen Gäste ab 16 Jahren. So bleibt das Hotel für alle ruhig."),
   ("Was ist im Preis enthalten?","Ihr Zimmer und ein volles Frühstück jeden Morgen. Mittag- und Abendessen finden Sie in den Tavernen des Dorfes, nur wenige Gehminuten entfernt."),
   ("Wann eröffnen Sie?","Wir eröffnen im Mai 2027 und haben bis Ende Oktober 2027 geöffnet. Das genaue Datum geben wir auf dieser Seite bekannt."),
   ("Wie sind die Stornobedingungen?","Flexible Tarife sind bis [X] Tage vor Anreise kostenlos stornierbar. Nicht erstattbare Frühbuchertarife können nicht storniert werden. Die genauen Bedingungen sehen Sie vor der Zahlung."),
   ("Gibt es Parkplätze?","Ja, kostenlose Parkplätze am Hotel."),
   ("Organisieren Sie einen Flughafentransfer?","Auf Wunsch buchen wir einen privaten Transfer gegen Aufpreis. Mit einem Mietwagen entdecken Sie den Süden von Rhodos am einfachsten.")],
  foot_reg="Lizenz (ΜΗΤΕ)", foot_rights="Alle Rechte vorbehalten.", foot_privacy="Datenschutz & Cookies",
),
}

def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def page(lang):
    t = T[lang]
    ids = ["concept","rooms","location","early-booking","faq"]
    alt = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}/{f if f!="index.html" else ""}">' for l,f in FILES.items())
    alt += f'\n<link rel="alternate" hreflang="x-default" href="{DOMAIN}/">'
    canon = f'{DOMAIN}/{FILES[lang] if FILES[lang]!="index.html" else ""}'
    ld = {"@context":"https://schema.org","@type":"Hotel","name":NAME,"description":t["desc"],
          "url":canon,"telephone":"[PHONE]","email":"[EMAIL]","image":f"{DOMAIN}/img/og-cover.jpg",
          "starRating":{"@type":"Rating","ratingValue":"4"},"priceRange":"[PRICE_RANGE e.g. €€]",
          "address":{"@type":"PostalAddress","streetAddress":"[STREET]","addressLocality":"Gennadi","addressRegion":"Rhodes","postalCode":"85109","addressCountry":"GR"},
          "geo":{"@type":"GeoCoordinates","latitude":"[LAT]","longitude":"[LNG]"},
          "checkinTime":"15:00","checkoutTime":"11:00","petsAllowed":False,
          "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ["Adults only","Breakfast included","Outdoor pool","Free parking","Free Wi-Fi"]]}
    nav = "".join(f'<a href="#{i}">{esc(n)}</a>' for i,n in zip(ids,t["nav"]))
    langs = "".join(f'<a href="{f}" hreflang="{l}" lang="{l}"{" aria-current=\"true\"" if l==lang else ""}>{l.upper()}</a>' for l,f in FILES.items())
    feats = "".join(f'<div class="feature"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h,p in t["features"])
    rooms = "".join(f'<article class="card"><figure class="ph {c}" role="img" aria-label="{esc(cap)}"><figcaption>PHOTO: {esc(cap)}</figcaption></figure><div class="txt"><h3>{esc(h)}</h3><p>{esc(p)}</p></div></article>'
                    for (h,p,cap),c in zip(t["rooms"],["stone","","sand"]))
    dist = "".join(f'<li><span>{esc(a)}</span><b>{esc(b)}</b></li>' for a,b in t["dist"])
    pts = "".join(f"<li>{esc(p)}</li>" for p in t["offer_points"])
    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in t["faq"])
    badges = "".join(f"<span>{esc(b)}</span>" for b in t["badges"])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(t["title"])}</title>
<meta name="description" content="{esc(t["desc"])}">
<link rel="canonical" href="{canon}">
{alt}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(NAME)}">
<meta property="og:title" content="{esc(t["title"])}">
<meta property="og:description" content="{esc(t["desc"])}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/img/og-cover.jpg">
<meta property="og:locale" content="{t["og_locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a4b55">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Commissioner:wght@400;600;700&family=Literata:opsz,wght@7..72,500;7..72,700&display=swap">
<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
<!-- ANALYTICS: paste Google Analytics 4 / Meta Pixel here ONLY behind a cookie-consent banner (see README.md) -->
</head>
<body>
<a class="skip" href="#main">{esc(t["skip"])}</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{FILES[lang]}">{esc(NAME)}</a>
  <nav class="nav" aria-label="Main"><div class="links">{nav}</div><div class="lang">{langs}</div>
  <a class="btn small" href="[BOOKING_ENGINE_URL]">{esc(t["book"])}</a></nav>
</div></header>
<main id="main">
<section class="hero" aria-labelledby="h1">
  <figure class="ph" role="img" aria-label="{esc(t["ph_hero"])}"><figcaption>PHOTO: {esc(t["ph_hero"])}</figcaption></figure>
  <div class="wrap">
    <p class="eyebrow">{esc(t["eyebrow"])}</p>
    <h1 id="h1">{esc(t["h1"])}</h1>
    <p class="lede">{esc(t["lede"])}</p>
    <div class="ctas"><a class="btn" href="[BOOKING_ENGINE_URL]">{esc(t["cta1"])}</a><a class="btn ghost" href="#early-booking">{esc(t["cta2"])}</a></div>
    <div class="badges">{badges}</div>
  </div>
</section>
<section id="concept"><div class="wrap">
  <h2>{esc(t["concept_h"])}</h2><p class="intro">{esc(t["concept_intro"])}</p>
  <div class="grid c4">{feats}</div>
</div></section>
<section id="rooms" class="alt rooms"><div class="wrap">
  <h2>{esc(t["rooms_h"])}</h2><p class="intro">{esc(t["rooms_intro"])}</p>
  <div class="grid c3">{rooms}</div>
</div></section>
<section id="location"><div class="wrap">
  <h2>{esc(t["loc_h"])}</h2><p class="intro">{esc(t["loc_intro"])}</p>
  <div class="grid c2">
    <div><ul class="dist">{dist}</ul><p class="note">{esc(t["dist_note"])}</p></div>
    <figure class="ph dusk" role="img" aria-label="{esc(t["ph_loc"])}"><figcaption>PHOTO: {esc(t["ph_loc"])}</figcaption></figure>
  </div>
</div></section>
<section id="early-booking" class="offer"><div class="wrap">
  <p class="eyebrow">{esc(t["offer_eyebrow"])}</p>
  <div class="grid c2">
    <div><p class="big">−20%</p><p>{esc(t["offer_until"])}</p></div>
    <div style="display:flex;flex-direction:column;gap:18px">
      <ul>{pts}</ul>
      <a class="btn" href="[BOOKING_ENGINE_URL]">{esc(t["cta1"])}</a>
      <div class="contact"><p>{esc(t["offer_contact"])}</p>
        <p>{esc(t["email_l"])}: <span>[EMAIL]</span></p>
        <p>{esc(t["phone_l"])}: <span>[PHONE]</span></p></div>
      <p class="note" style="color:inherit;opacity:.8">{esc(t["offer_note"])}</p>
    </div>
  </div>
</div></section>
<section id="faq"><div class="wrap">
  <h2>{esc(t["faq_h"])}</h2><div>{faq}</div>
</div></section>
</main>
<footer><div class="wrap">
  <p><strong>{esc(NAME)}</strong> · Gennadi 851 09, Rhodes, Greece</p>
  <p>{esc(t["foot_reg"])}: [ΜΗΤΕ_NUMBER] · {esc(t["email_l"])}: [EMAIL] · {esc(t["phone_l"])}: [PHONE]</p>
  <p><a href="[PRIVACY_URL]">{esc(t["foot_privacy"])}</a> · © 2027 {esc(NAME)}. {esc(t["foot_rights"])}</p>
</div></footer>
</body>
</html>
'''

for l,f in FILES.items():
    (OUT/f).write_text(page(l), encoding="utf-8")

(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(
  f'  <url><loc>{DOMAIN}/{f if f!="index.html" else ""}</loc>' + "".join(f'<xhtml:link rel="alternate" hreflang="{l2}" href="{DOMAIN}/{f2 if f2!="index.html" else ""}"/>' for l2,f2 in FILES.items()) + '</url>\n'
  for f in FILES.values()) + '</urlset>\n', encoding="utf-8")
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
print("ok")
