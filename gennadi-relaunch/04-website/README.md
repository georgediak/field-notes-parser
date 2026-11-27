# Pre-launch ιστοσελίδα · Gennadi Seaside · Adults Only

Σελίδα «Opening May 2027» σε τρεις γλώσσες, έτοιμη να ανέβει σε οποιονδήποτε host. Είναι στατικά αρχεία χωρίς JavaScript και χωρίς βάση δεδομένων.

## Τι περιέχει

| Αρχείο | Ρόλος |
|---|---|
| `index.html` | Αγγλικά (κύρια γλώσσα) |
| `el.html` | Ελληνικά |
| `de.html` | Γερμανικά |
| `styles.css` | Όλη η εμφάνιση (χρώματα στην αρχή του αρχείου, στο `:root`) |
| `sitemap.xml`, `robots.txt` | Για τη Google, με hreflang για τις 3 γλώσσες |
| `IMAGES-NEEDED.md` | Λίστα φωτογραφιών που χρειάζονται για τα placeholders |

Ενότητες: hero, η ιδέα, δωμάτια, τοποθεσία με αποστάσεις, Early Booking −20% έως 31/1/2027, ερωτήσεις, footer με ΜΗΤΕ. Κάθε σελίδα έχει title και meta description στη γλώσσα της, Open Graph και schema.org `Hotel` (JSON-LD).

## Ανέβασμα σε 15 λεπτά (Netlify Drop)

1. Αντικαταστήστε τα placeholders (πίνακας παρακάτω) σε **και τα 3** HTML αρχεία, καθώς και στα `sitemap.xml` και `robots.txt`.
2. Ανοίξτε https://app.netlify.com/drop και σύρετε μέσα **ολόκληρο τον φάκελο** `04-website`.
3. Σε 1 λεπτό η σελίδα είναι online σε διεύθυνση `*.netlify.app`.
4. Domain: στο Netlify πηγαίνετε Site settings → Domain management → Add domain και ακολουθείτε τις οδηγίες DNS στον πάροχο του domain. Το HTTPS ενεργοποιείται αυτόματα.
5. Στη Google Search Console προσθέστε το domain και υποβάλετε το `sitemap.xml`.
6. Βάλτε τη διεύθυνση στο Google Business Profile, στο πεδίο «Ιστότοπος».

Εναλλακτικά, η web agency μπορεί να πάρει τα αρχεία ως έχουν ή να τα περάσει σε WordPress: τα κείμενα και η δομή είναι τα ίδια.

## Τι να αντικαταστήσετε (Find & Replace σε όλα τα αρχεία)

| Placeholder | Με τι |
|---|---|
| `[BOOKING_ENGINE_URL]` | Link του booking engine (π.χ. WebHotelier, SiteMinder, Cloudbeds) |
| `[EMAIL]` | Email κρατήσεων |
| `[PHONE]` | Τηλέφωνο με +30 |
| `[ΜΗΤΕ_NUMBER]` | Αριθμός ΜΗΤΕ (υποχρεωτικός) |
| `gennadiseasideresort.gr` | Το domain χωρίς `https://` (π.χ. `gennadiseaside.com`) |
| `[STREET]`, `[LAT]`, `[LNG]` | Διεύθυνση και συντεταγμένες από τη Google |
| `[PRICE_RANGE e.g. €€]` | π.χ. `€€` |
| `[PRIVACY_URL]` | Σελίδα πολιτικής απορρήτου και cookies |
| `[X]` (στις ερωτήσεις) | Ημέρες δωρεάν ακύρωσης |

**Αλλαγή ονόματος:** το όνομα `Gennadi Seaside · Adults Only` είναι γραμμένο σε ένα μόνο σημείο της πηγής, τη μεταβλητή `NAME` στο `_source/build_site.py`. Αλλάξτε τη και τρέξτε `python3 _source/build_site.py .` για να ξαναφτιαχτούν και οι 3 σελίδες (προσοχή: αυτό σβήνει τυχόν χειροκίνητες αλλαγές στα HTML). Στα τελικά αρχεία κάντε Find & Replace της ακριβούς φράσης `Gennadi Seaside · Adults Only` σε όλα τα `.html`. Εμφανίζεται στο logo, στους τίτλους, στο Open Graph, στο JSON-LD και στο footer.

**Ηλικία:** η σελίδα γράφει 16+. Αν αποφασίσετε 18+, αλλάξτε το `16` στις ενότητες «Badges», «Μόνο για ενήλικες» και στις ερωτήσεις, σε όλες τις γλώσσες.

## Σύνδεση booking engine

- Όλα τα κουμπιά «Book / Κράτηση / Buchen» δείχνουν στο `[BOOKING_ENGINE_URL]`. Αν το engine δίνει link ανά γλώσσα (π.χ. `?lang=de`), βάλτε το αντίστοιχο σε κάθε αρχείο.
- Στο engine δημιουργήστε το rate plan «Early Booking −20%» (έως 31/1/2027) και ενεργοποιήστε τα Google free booking links / Google Hotel Ads μέσω του channel manager.
- Η τιμή στο site δεν πρέπει να είναι ποτέ ακριβότερη από αυτή στα OTA.

## Google Analytics 4 και Meta Pixel (GDPR)

- Στο `<head>` κάθε σελίδας υπάρχει το σχόλιο `<!-- ANALYTICS: … -->`. Εκεί μπαίνουν οι κωδικοί.
- **Υποχρεωτικό στην ΕΕ:** τα tracking scripts φορτώνουν **μόνο μετά από συγκατάθεση** του επισκέπτη. Χρησιμοποιήστε cookie banner (π.χ. Cookiebot, CookieYes, Complianz) με **Google Consent Mode v2**, κουμπί «Απόρριψη» ισότιμο με το «Αποδοχή» και σελίδα πολιτικής cookies (`[PRIVACY_URL]`).
- Στο GA4 ορίστε ως conversion το κλικ προς το booking engine και, αν το engine το υποστηρίζει, την ολοκληρωμένη κράτηση (cross-domain tracking).
- Το Meta Pixel χρησιμεύει για retargeting όσων είδαν τη σελίδα. Συνδέστε το με την καμπάνια Early Booking.

## Πριν ανέβει, ελέγξτε

- [ ] Κανένα `[…]` placeholder δεν έμεινε (αναζήτηση για `[`)
- [ ] Οι αποστάσεις είναι σωστές (είναι κατά προσέγγιση)
- [ ] Τα «4★» και «adults only» ταιριάζουν με την επίσημη κατάταξη και την άδεια
- [ ] Οι φωτογραφίες είναι πραγματικές ή γράφουν «Render»
