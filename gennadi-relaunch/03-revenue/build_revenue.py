import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

OUT = "/home/user/field-notes-parser/gennadi-relaunch/03-revenue/gennadi-revenue-2027.xlsx"
wb = Workbook()

INPUT = PatternFill("solid", fgColor="FFF4D6")
HEAD = PatternFill("solid", fgColor="0D6C78")
SUB = PatternFill("solid", fgColor="E1EFF1")
EXF = PatternFill("solid", fgColor="EEEEEE")
WH = Font(bold=True, color="FFFFFF")
B = Font(bold=True)
TITLE = Font(bold=True, size=14, color="0D6C78")
NOTE = Font(italic=True, size=9, color="666666")
EUR = '#,##0 "€"'
EUR2 = '#,##0.00 "€"'
PCT = '0.0%'
DATE = 'dd/mm/yyyy'


def header(ws, row, labels, col=1):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=l)
        c.fill = HEAD; c.font = WH; c.alignment = Alignment(wrap_text=True, vertical="center")


def widths(ws, ws_widths):
    for i, w in enumerate(ws_widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w

# ---------------- Assumptions ----------------
A = wb.active
A.title = "Assumptions"
widths(A, [34, 14, 14, 14, 14, 14, 40])
A["A1"] = "Gennadi Seaside, Adults Only B&B: Παραδοχές 2027"; A["A1"].font = TITLE
A["A2"] = "Κίτρινα κελιά = εισαγωγή/παραδοχή. Όλες οι τιμές είναι ΠΑΡΑΔΟΧΕΣ προς επιβεβαίωση, εκτός όπου σημειώνεται 'evidence'."; A["A2"].font = NOTE

A["A4"] = "Σύνολο δωματίων"; A["B4"] = 104; A["B4"].fill = INPUT
A["C4"] = "Πηγές αναφέρουν 103–105 δωμάτια (evidence)"; A["C4"].font = NOTE

# Room types: rows 7-10
A["A6"] = "Τύποι δωματίων & BAR (€/δωμάτιο/νύχτα, 2 ενήλικες, με πρωινό)"; A["A6"].font = B
header(A, 7, ["Τύπος δωματίου", "Πλήθος", "Low", "Shoulder", "High", "Peak", "Σχόλιο"])
rooms = [
    ("Double Garden/Pool View", 40, 105, 125, 155, 175),
    ("Double Sea View", 36, 125, 150, 185, 210),
    ("Superior Sea View", 20, 150, 180, 220, 250),
    ("Junior Suite", 8, 190, 230, 280, 320),
]
for i, r in enumerate(rooms):
    row = 8 + i
    for j, v in enumerate(r):
        c = A.cell(row=row, column=1 + j, value=v)
        if j >= 1:
            c.fill = INPUT
        if j >= 2:
            c.number_format = EUR
A["G8"] = "Παραδοχή. Comp set: Boutique 5 ~$206–403, Lindos Imperial ~$193 (evidence, Kayak snapshots)"; A["G8"].font = NOTE
A["A12"] = "Σύνολο / έλεγχος"; A["A12"].font = B
A["B12"] = "=SUM(B8:B11)"
A["C12"] = '=IF(B12=B4,"OK","Δεν ταιριάζει με το σύνολο δωματίων")'

# Seasons: rows 15-23, sorted by start date (for LOOKUP)
A["A14"] = "Περίοδοι (ταξινομημένες κατά ημερομηνία έναρξης)"; A["A14"].font = B
header(A, 15, ["Έναρξη", "Περίοδος", "Min stay (νύχτες)", "", "", "", "Σχόλιο"])
seasons = [
    (dt.date(2027, 5, 15), "Low", 2),
    (dt.date(2027, 6, 1), "Shoulder", 3),
    (dt.date(2027, 7, 1), "High", 4),
    (dt.date(2027, 7, 15), "Peak", 5),
    (dt.date(2027, 8, 26), "High", 4),
    (dt.date(2027, 9, 16), "Shoulder", 3),
    (dt.date(2027, 10, 1), "Low", 2),
    (dt.date(2027, 10, 16), "Closed", 0),
]
for i, (d, s, m) in enumerate(seasons):
    row = 16 + i
    A.cell(row=row, column=1, value=d).number_format = DATE
    A.cell(row=row, column=2, value=s)
    A.cell(row=row, column=3, value=m)
    for col in (1, 2, 3):
        A.cell(row=row, column=col).fill = INPUT
A["G16"] = "Άνοιγμα 15/5/2027. Για άνοιγμα 1/6 αλλάξτε την 1η γραμμή και τις ημέρες στο Budget."; A["G16"].font = NOTE
SEASON_START = "Assumptions!$A$16:$A$23"
SEASON_NAME = "Assumptions!$B$16:$B$23"
SEASON_MIN = "Assumptions!$C$16:$C$23"

# Rate plans rows 27-31
A["A26"] = "Rate plans (έκπτωση επί BAR)"; A["A26"].font = B
header(A, 27, ["Rate plan", "Έκπτωση", "Ισχύει έως", "", "", "", "Σχόλιο"])
plans = [
    ("BAR Flexible", 0.0, None, "Δωρεάν ακύρωση έως 14 ημέρες πριν"),
    ("Early Booking 1", 0.20, dt.date(2027, 1, 31), "Μη επιστρέψιμη ή 30% προκαταβολή"),
    ("Early Booking 2", 0.15, dt.date(2027, 3, 31), ""),
    ("Non-refundable", 0.10, None, "Πλήρης προπληρωμή"),
    ("Long stay 7+", 0.05, None, "Συνδυάζεται μόνο με BAR"),
]
for i, (n, d, until, note) in enumerate(plans):
    row = 28 + i
    A.cell(row=row, column=1, value=n)
    c = A.cell(row=row, column=2, value=d); c.number_format = PCT; c.fill = INPUT
    if until:
        c = A.cell(row=row, column=3, value=until); c.number_format = DATE
    A.cell(row=row, column=7, value=note).font = NOTE
A["A34"] = "Μέση πραγματοποιημένη έκπτωση (mix rate plans)"; A["B34"] = 0.12; A["B34"].number_format = PCT; A["B34"].fill = INPUT
A["G34"] = "Παραδοχή: ADR = μέσο σταθμισμένο BAR × (1 − αυτή η έκπτωση)"; A["G34"].font = NOTE

# Channels rows 38-42
A["A36"] = "Κανάλια"; A["A36"].font = B
header(A, 37, ["Κανάλι", "Κόστος (% προμήθεια/έκπτωση)", "Mix (% εσόδων)", "", "", "", "Σχόλιο"])
chans = [
    ("Direct", 0.03, 0.20, "Booking engine + κάρτες, ~3%"),
    ("Booking.com", 0.17, 0.35, "Προμήθεια ~15–18% (παραδοχή)"),
    ("Expedia", 0.18, 0.10, "Προμήθεια ~15–20% (παραδοχή)"),
    ("Tour Operator", 0.30, 0.30, "Net rate ≈ BAR −30% (παραδοχή συμβολαίου)"),
    ("Other OTA", 0.15, 0.05, "Trip.com, Hotelbeds κλπ"),
]
for i, (n, cst, mix, note) in enumerate(chans):
    row = 38 + i
    A.cell(row=row, column=1, value=n)
    c = A.cell(row=row, column=2, value=cst); c.number_format = PCT; c.fill = INPUT
    c = A.cell(row=row, column=3, value=mix); c.number_format = PCT; c.fill = INPUT
    A.cell(row=row, column=7, value=note).font = NOTE
A["A43"] = "Σύνολο / σταθμισμένο κόστος"; A["A43"].font = B
A["C43"] = "=SUM(C38:C42)"; A["C43"].number_format = PCT
A["B43"] = "=SUMPRODUCT(B38:B42,C38:C42)"; A["B43"].number_format = PCT
A["D43"] = '=IF(ROUND(C43,4)=1,"OK","Το mix πρέπει να είναι 100%")'

# Monthly occupancy rows 47-52
A["A45"] = "Στόχος πληρότητας ανά μήνα"; A["A45"].font = B
header(A, 46, ["Μήνας", "Αρ. μήνα", "Ημέρες λειτουργίας", "Στόχος πληρότητας", "", "", "Σχόλιο"])
months = [("Μάιος", 5, 17, 0.45), ("Ιούνιος", 6, 30, 0.65), ("Ιούλιος", 7, 31, 0.80),
          ("Αύγουστος", 8, 31, 0.85), ("Σεπτέμβριος", 9, 30, 0.72), ("Οκτώβριος", 10, 15, 0.45)]
for i, (n, m, d, o) in enumerate(months):
    row = 47 + i
    A.cell(row=row, column=1, value=n)
    A.cell(row=row, column=2, value=m)
    c = A.cell(row=row, column=3, value=d); c.fill = INPUT
    c = A.cell(row=row, column=4, value=o); c.number_format = PCT; c.fill = INPUT
A["G47"] = "1ο έτος μετά το rebrand. Συντηρητικοί στόχοι (παραδοχή)"; A["G47"].font = NOTE
A.freeze_panes = "A4"

# ---------------- Rate Grid ----------------
R = wb.create_sheet("Rate Grid")
widths(R, [12, 7, 7, 11, 13, 13, 13, 13, 14, 9, 48])
R["A1"] = "Ημερήσιο Rate Grid (BAR, € με πρωινό)"; R["A1"].font = TITLE
header(R, 3, ["Ημερομηνία", "Ημέρα", "Μήνας", "Περίοδος",
              "Garden/Pool", "Sea View", "Superior SV", "Jr Suite", "Σταθμ. BAR", "Min stay", "Σημειώσεις (αργίες/αγορές, κατά προσέγγιση)"])
notes = {
    dt.date(2027, 5, 15): "Άνοιγμα (Ορθόδοξο Πάσχα 2/5/2027, πριν το άνοιγμα)",
    dt.date(2027, 5, 17): "Whit Monday (DE/NL/DK/NO): γερμανικές Pfingstferien ~18–28/5 (BY, κατά προσέγγιση)",
    dt.date(2027, 5, 31): "UK late May bank holiday + half-term ~31/5–4/6 (κατά προσέγγιση)",
    dt.date(2027, 6, 19): "Ελληνικό τριήμερο Αγίου Πνεύματος 19–21/6 (υπολογισμός, επιβεβαιώστε)",
    dt.date(2027, 6, 21): "Δευτέρα Αγίου Πνεύματος (υπολογισμός: Πάσχα + 50 ημέρες)",
    dt.date(2027, 6, 24): "Midsummer Σκανδιναβία ~24–26/6, ξεκινούν σκανδιναβικές διακοπές",
    dt.date(2027, 7, 15): "Peak: UK σχολικές διακοπές από ~21/7, πολλά γερμανικά κρατίδια",
    dt.date(2027, 8, 15): "Δεκαπενταύγουστος: εγχώρια ζήτηση",
    dt.date(2027, 8, 30): "UK summer bank holiday (30/8)",
    dt.date(2027, 9, 16): "Shoulder: ζευγάρια 50+, κατάλληλο για adults only",
    dt.date(2027, 10, 3): "Tag der Deutschen Einheit / αρχές γερμανικών φθινοπωρινών διακοπών (κάποια κρατίδια)",
    dt.date(2027, 10, 15): "Τελευταία νύχτα λειτουργίας",
}
d = dt.date(2027, 5, 15)
r = 4
BAR = "Assumptions!$C$8:$F$11"
while d <= dt.date(2027, 10, 15):
    R.cell(row=r, column=1, value=d).number_format = DATE
    R.cell(row=r, column=2, value=f'=TEXT(A{r},"ddd")')
    R.cell(row=r, column=3, value=f"=MONTH(A{r})")
    R.cell(row=r, column=4, value=f"=LOOKUP(A{r},{SEASON_START},{SEASON_NAME})")
    for k in range(4):
        c = R.cell(row=r, column=5 + k,
                   value=f'=INDEX({BAR},{k+1},MATCH($D{r},Assumptions!$C$7:$F$7,0))')
        c.number_format = EUR
    c = R.cell(row=r, column=9, value=f"=SUMPRODUCT(E{r}:H{r},TRANSPOSE(Assumptions!$B$8:$B$11))/Assumptions!$B$12")
    c.number_format = EUR2
    R.cell(row=r, column=10, value=f"=LOOKUP(A{r},{SEASON_START},{SEASON_MIN})")
    if d in notes:
        R.cell(row=r, column=11, value=notes[d])
    r += 1
    d += dt.timedelta(days=1)
RG_LAST = r - 1
R.freeze_panes = "B4"
R.auto_filter.ref = f"A3:K{RG_LAST}"

# Replace SUMPRODUCT/TRANSPOSE (array issue) with explicit weighted sum for robustness
for rr in range(4, RG_LAST + 1):
    R.cell(row=rr, column=9, value=(
        f"=(E{rr}*Assumptions!$B$8+F{rr}*Assumptions!$B$9+G{rr}*Assumptions!$B$10+H{rr}*Assumptions!$B$11)/Assumptions!$B$12"))

# ---------------- Budget ----------------
G = wb.create_sheet("Budget 2027", 1)
widths(G, [30, 13, 13, 13, 13, 13, 13, 15])
G["A1"] = "Budget 2027: Rooms Revenue (με πρωινό)"; G["A1"].font = TITLE
G["A2"] = "Όλα υπολογίζονται από Assumptions + Rate Grid. Μην πληκτρολογείτε εδώ."; G["A2"].font = NOTE
header(G, 4, ["Μέγεθος", "Μάιος", "Ιούνιος", "Ιούλιος", "Αύγουστος", "Σεπτέμβριος", "Οκτώβριος", "Σύνολο"])
labels = ["Ημέρες λειτουργίας", "Διαθέσιμες νύχτες δωματίων", "Στόχος πληρότητας", "Πωλημένες νύχτες (RN)",
          "Μέσο σταθμισμένο BAR", "ADR (μετά από εκπτώσεις)", "Rooms revenue (μικτά)",
          "Κόστος διανομής", "Καθαρά έσοδα μετά προμηθειών", "RevPAR", "Net RevPAR"]
for i, l in enumerate(labels):
    G.cell(row=5 + i, column=1, value=l).font = B
for j in range(6):
    col = get_column_letter(2 + j)
    ar = 47 + j
    G[f"{col}5"] = f"=Assumptions!C{ar}"
    G[f"{col}6"] = f"={col}5*Assumptions!$B$4"
    G[f"{col}7"] = f"=Assumptions!D{ar}"; G[f"{col}7"].number_format = PCT
    G[f"{col}8"] = f"=ROUND({col}6*{col}7,0)"
    G[f"{col}9"] = f"=AVERAGEIFS('Rate Grid'!$I$4:$I${RG_LAST},'Rate Grid'!$C$4:$C${RG_LAST},Assumptions!B{ar})"; G[f"{col}9"].number_format = EUR
    G[f"{col}10"] = f"={col}9*(1-Assumptions!$B$34)"; G[f"{col}10"].number_format = EUR
    G[f"{col}11"] = f"={col}8*{col}10"; G[f"{col}11"].number_format = EUR
    G[f"{col}12"] = f"={col}11*Assumptions!$B$43"; G[f"{col}12"].number_format = EUR
    G[f"{col}13"] = f"={col}11-{col}12"; G[f"{col}13"].number_format = EUR
    G[f"{col}14"] = f"=IFERROR({col}11/{col}6,0)"; G[f"{col}14"].number_format = EUR2
    G[f"{col}15"] = f"=IFERROR({col}13/{col}6,0)"; G[f"{col}15"].number_format = EUR2
G["H5"] = "=SUM(B5:G5)"; G["H6"] = "=SUM(B6:G6)"
G["H7"] = "=IFERROR(H8/H6,0)"; G["H7"].number_format = PCT
G["H8"] = "=SUM(B8:G8)"
G["H9"] = "=IFERROR(SUMPRODUCT(B9:G9,B8:G8)/H8,0)"; G["H9"].number_format = EUR
G["H10"] = "=IFERROR(H11/H8,0)"; G["H10"].number_format = EUR
for rr in (11, 12, 13):
    G[f"H{rr}"] = f"=SUM(B{rr}:G{rr})"; G[f"H{rr}"].number_format = EUR
G["H14"] = "=IFERROR(H11/H6,0)"; G["H14"].number_format = EUR2
G["H15"] = "=IFERROR(H13/H6,0)"; G["H15"].number_format = EUR2
for rr in range(5, 16):
    G[f"H{rr}"].font = B

G["A17"] = "Έσοδα ανά κανάλι (μικτά)"; G["A17"].font = B
header(G, 18, ["Κανάλι", "Μάιος", "Ιούνιος", "Ιούλιος", "Αύγουστος", "Σεπτέμβριος", "Οκτώβριος", "Σύνολο"])
for i in range(5):
    row = 19 + i
    G.cell(row=row, column=1, value=f"=Assumptions!A{38+i}")
    for j in range(6):
        col = get_column_letter(2 + j)
        c = G[f"{col}{row}"]; c.value = f"={col}$11*Assumptions!$C${38+i}"; c.number_format = EUR
    G[f"H{row}"] = f"=SUM(B{row}:G{row})"; G[f"H{row}"].number_format = EUR
G.freeze_panes = "B5"

# ---------------- Pickup Tracker ----------------
P = wb.create_sheet("Pickup Tracker")
widths(P, [12, 13, 12, 12, 8, 24, 16, 18, 14, 12, 10, 12, 12])
P["A1"] = "Pickup Tracker: μία γραμμή ανά κράτηση (export από channel manager)"; P["A1"].font = TITLE
P["A2"] = ("Οι γκρι γραμμές EX-xx είναι ΠΑΡΑΔΕΙΓΜΑΤΑ: σβήστε τις μόλις μπουν πραγματικές κρατήσεις. "
           "Ο μήνας διαμονής λογίζεται με βάση την άφιξη (απλοποίηση).")
P["A2"].font = NOTE
cols = ["Booking ID", "Ημ/νία κράτησης", "Άφιξη", "Αναχώρηση", "Νύχτες", "Τύπος δωματίου", "Κανάλι",
        "Rate plan", "Σύνολο € (μικτό)", "Status", "Μήνας διαμονής", "ADR", "Σημείωση"]
header(P, 3, cols)
examples = [
    ("EX-01", dt.date(2026, 12, 22), dt.date(2027, 6, 5), dt.date(2027, 6, 12), "Double Sea View", "Direct", "Early Booking 1", 840),
    ("EX-02", dt.date(2026, 12, 23), dt.date(2027, 7, 18), dt.date(2027, 7, 25), "Superior Sea View", "Booking.com", "Early Booking 1", 1400),
    ("EX-03", dt.date(2026, 12, 27), dt.date(2027, 5, 20), dt.date(2027, 5, 24), "Double Garden/Pool View", "Booking.com", "Non-refundable", 378),
    ("EX-04", dt.date(2026, 12, 28), dt.date(2027, 8, 10), dt.date(2027, 8, 17), "Junior Suite", "Direct", "Early Booking 1", 1792),
    ("EX-05", dt.date(2026, 12, 29), dt.date(2027, 9, 18), dt.date(2027, 9, 25), "Double Sea View", "Expedia", "Early Booking 1", 840),
    ("EX-06", dt.date(2026, 12, 30), dt.date(2027, 6, 20), dt.date(2027, 6, 23), "Double Garden/Pool View", "Direct", "BAR Flexible", 375),
    ("EX-07", dt.date(2027, 1, 2), dt.date(2027, 7, 2), dt.date(2027, 7, 9), "Double Sea View", "Tour Operator", "TO contract", 906),
    ("EX-08", dt.date(2027, 1, 3), dt.date(2027, 8, 20), dt.date(2027, 8, 27), "Superior Sea View", "Booking.com", "Early Booking 1", 1400),
    ("EX-09", dt.date(2027, 1, 4), dt.date(2027, 10, 3), dt.date(2027, 10, 7), "Double Garden/Pool View", "Other OTA", "Non-refundable", 378),
    ("EX-10", dt.date(2027, 1, 5), dt.date(2027, 6, 12), dt.date(2027, 6, 19), "Double Sea View", "Booking.com", "BAR Flexible", 1050),
]
MAXR = 1000
for i, e in enumerate(examples):
    row = 4 + i
    for j, v in enumerate(e):
        colidx = [1, 2, 3, 4, 6, 7, 8, 9][j]
        c = P.cell(row=row, column=colidx, value=v)
        if colidx in (2, 3, 4):
            c.number_format = DATE
        if colidx == 9:
            c.number_format = EUR
    P.cell(row=row, column=10, value="Cancelled" if e[0] == "EX-09" else "Confirmed")
    P.cell(row=row, column=13, value="EXAMPLE")
    for colidx in range(1, 14):
        P.cell(row=row, column=colidx).fill = EXF
for row in range(4, MAXR + 1):
    P[f"E{row}"] = f'=IF(AND(ISNUMBER(C{row}),ISNUMBER(D{row})),D{row}-C{row},"")'
    P[f"K{row}"] = f'=IF(ISNUMBER(C{row}),MONTH(C{row}),"")'
    P[f"L{row}"] = f'=IF(AND(ISNUMBER(E{row}),E{row}>0),I{row}/E{row},"")'
    P[f"L{row}"].number_format = EUR
    if row >= 14:
        for colidx in (2, 3, 4):
            P.cell(row=row, column=colidx).number_format = DATE
        P[f"I{row}"].number_format = EUR
dv_type = DataValidation(type="list", formula1="=Assumptions!$A$8:$A$11", allow_blank=True)
dv_ch = DataValidation(type="list", formula1="=Assumptions!$A$38:$A$42", allow_blank=True)
dv_st = DataValidation(type="list", formula1='"Confirmed,Cancelled,Option"', allow_blank=True)
for dv, col in ((dv_type, "F"), (dv_ch, "G"), (dv_st, "J")):
    P.add_data_validation(dv); dv.add(f"{col}4:{col}{MAXR}")
P.freeze_panes = "A4"
P.auto_filter.ref = f"A3:M{MAXR}"

# ---------------- Dashboard ----------------
D = wb.create_sheet("Dashboard", 1)
widths(D, [24, 14, 14, 14, 14, 14, 14, 14])
D["A1"] = "Sales Dashboard: On the Books vs Budget 2027"; D["A1"].font = TITLE
D["A2"] = "Ημερομηνία αναφοράς"; D["B2"] = "=TODAY()"; D["B2"].number_format = DATE; D["B2"].fill = INPUT
D["C2"] = "Μπορείτε να γράψετε σταθερή ημερομηνία για ιστορική αναφορά"; D["C2"].font = NOTE
D["A3"] = "Μετράνε μόνο κρατήσεις με Status = Confirmed. Σβήστε τα παραδείγματα EX-xx πριν από την πραγματική χρήση."; D["A3"].font = NOTE

PT = "'Pickup Tracker'"
rngE = f"{PT}!$E$4:$E${MAXR}"; rngI = f"{PT}!$I$4:$I${MAXR}"; rngJ = f"{PT}!$J$4:$J${MAXR}"
rngK = f"{PT}!$K$4:$K${MAXR}"; rngG = f"{PT}!$G$4:$G${MAXR}"; rngB = f"{PT}!$B$4:$B${MAXR}"

header(D, 5, ["Μήνας διαμονής", "OTB νύχτες", "Budget νύχτες", "% νυχτών", "OTB έσοδα", "Budget έσοδα", "% εσόδων", "OTB ADR"])
mnames = ["Μάιος", "Ιούνιος", "Ιούλιος", "Αύγουστος", "Σεπτέμβριος", "Οκτώβριος"]
for j, mn in enumerate(mnames):
    row = 6 + j
    m = 5 + j
    bcol = get_column_letter(2 + j)
    D[f"A{row}"] = mn
    D[f"B{row}"] = f'=SUMIFS({rngE},{rngK},{m},{rngJ},"Confirmed")'
    D[f"C{row}"] = f"='Budget 2027'!{bcol}8"
    D[f"D{row}"] = f"=IFERROR(B{row}/C{row},0)"; D[f"D{row}"].number_format = PCT
    D[f"E{row}"] = f'=SUMIFS({rngI},{rngK},{m},{rngJ},"Confirmed")'; D[f"E{row}"].number_format = EUR
    D[f"F{row}"] = f"='Budget 2027'!{bcol}11"; D[f"F{row}"].number_format = EUR
    D[f"G{row}"] = f"=IFERROR(E{row}/F{row},0)"; D[f"G{row}"].number_format = PCT
    D[f"H{row}"] = f"=IFERROR(E{row}/B{row},0)"; D[f"H{row}"].number_format = EUR
D["A12"] = "Σύνολο"; D["A12"].font = B
for col in "BCEF":
    D[f"{col}12"] = f"=SUM({col}6:{col}11)"; D[f"{col}12"].font = B
D["E12"].number_format = EUR; D["F12"].number_format = EUR
D["D12"] = "=IFERROR(B12/C12,0)"; D["D12"].number_format = PCT
D["G12"] = "=IFERROR(E12/F12,0)"; D["G12"].number_format = PCT
D["H12"] = "=IFERROR(E12/B12,0)"; D["H12"].number_format = EUR
for rng in ("D6:D11", "G6:G11"):
    D.conditional_formatting.add(rng, ColorScaleRule(start_type="num", start_value=0, start_color="F7E3DF",
                                                     mid_type="num", mid_value=0.5, mid_color="F8ECD9",
                                                     end_type="num", end_value=1, end_color="E0F1E6"))

header(D, 14, ["Κανάλι", "OTB έσοδα", "Μερίδιο", "Στόχος mix", "Διαφορά", "", "", ""])
for i in range(5):
    row = 15 + i
    D[f"A{row}"] = f"=Assumptions!A{38+i}"
    D[f"B{row}"] = f'=SUMIFS({rngI},{rngG},A{row},{rngJ},"Confirmed")'; D[f"B{row}"].number_format = EUR
    D[f"C{row}"] = f"=IFERROR(B{row}/SUM($B$15:$B$19),0)"; D[f"C{row}"].number_format = PCT
    D[f"D{row}"] = f"=Assumptions!C{38+i}"; D[f"D{row}"].number_format = PCT
    D[f"E{row}"] = f"=C{row}-D{row}"; D[f"E{row}"].number_format = '+0.0%;-0.0%;0.0%'
D.conditional_formatting.add("E15:E19", CellIsRule(operator="lessThan", formula=["-0.05"], font=Font(color="B13E2C", bold=True)))

D["A21"] = "Pickup & KPIs"; D["A21"].font = B
kp = [
    ("Νέες κρατήσεις τελευταίες 7 ημέρες", f'=COUNTIFS({rngB},">="&($B$2-6),{rngB},"<="&$B$2,{rngJ},"Confirmed")', None),
    ("Νύχτες pickup 7 ημερών", f'=SUMIFS({rngE},{rngB},">="&($B$2-6),{rngB},"<="&$B$2,{rngJ},"Confirmed")', None),
    ("Έσοδα pickup 7 ημερών", f'=SUMIFS({rngI},{rngB},">="&($B$2-6),{rngB},"<="&$B$2,{rngJ},"Confirmed")', EUR),
    ("Νέες κρατήσεις τελευταίες 28 ημέρες", f'=COUNTIFS({rngB},">="&($B$2-27),{rngB},"<="&$B$2,{rngJ},"Confirmed")', None),
    ("Σύνολο κρατήσεων (Confirmed)", f'=COUNTIFS({rngJ},"Confirmed")', None),
    ("Ποσοστό ακυρώσεων", f'=IFERROR(COUNTIFS({rngJ},"Cancelled")/(COUNTIFS({rngJ},"Confirmed")+COUNTIFS({rngJ},"Cancelled")),0)', PCT),
    ("Μερίδιο direct", "=C15", PCT),
    ("Μέση διάρκεια διαμονής (νύχτες)", f'=IFERROR(SUMIFS({rngE},{rngJ},"Confirmed")/COUNTIFS({rngJ},"Confirmed"),0)', '0.0'),
    ("OTB RevPAR σεζόν", "=IFERROR(E12/'Budget 2027'!H6,0)", EUR2),
]
for i, (l, f, fmt) in enumerate(kp):
    row = 22 + i
    D[f"A{row}"] = l
    D[f"B{row}"] = f
    if fmt:
        D[f"B{row}"].number_format = fmt
    D[f"B{row}"].font = B
D.freeze_panes = "A5"

wb.save(OUT)
print("saved", OUT, "rate grid rows", RG_LAST)
