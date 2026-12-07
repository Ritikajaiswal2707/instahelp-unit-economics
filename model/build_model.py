import os
HERE = os.path.dirname(os.path.abspath(__file__))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import CellIsRule

LETTER = "https://nsearchives.nseindia.com/corporate/URBANCO_16102026160706_Urban_Company_Shareholders_Letter_Q2_FY27.pdf"
TRANSCRIPT = "https://nsearchives.nseindia.com/corporate/URBANCO_17102026193006_Urban_Company_Transcript_16102026.pdf"

F = "Arial"
BLUE = Font(name=F, color="0000FF")
BLACK = Font(name=F)
GREEN = Font(name=F, color="008000")
BOLD = Font(name=F, bold=True)
TITLE = Font(name=F, bold=True, size=14)
NOTE = Font(name=F, italic=True, size=9, color="555555")
HDR_FILL = PatternFill("solid", fgColor="1F3864")
HDR_FONT = Font(name=F, bold=True, color="FFFFFF")
YELLOW = PatternFill("solid", fgColor="FFFF00")
GREY = PatternFill("solid", fgColor="F2F2F2")
thin = Side(style="thin", color="BFBFBF")
BOX = Border(top=thin, bottom=thin, left=thin, right=thin)

CR = '#,##0;(#,##0);-'
RS = '"₹"#,##0;("₹"#,##0);-'
PCT = '0.0%;(0.0%);-'

wb = Workbook()

def hdr(ws, row, values, col=1):
    for i, v in enumerate(values):
        c = ws.cell(row=row, column=col + i, value=v)
        c.font = HDR_FONT; c.fill = HDR_FILL; c.alignment = Alignment(horizontal="center", wrap_text=True); c.border = BOX

def setw(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

# ---------------- README ----------------
ws = wb.active; ws.title = "README"
setw(ws, [110])
lines = [
    ("InstaHelp unit economics: can consolidated Adj. EBITDA break even by Q3 FY28?", TITLE),
    ("", BLACK),
    ("Question: Urban Company targets consolidated Adj. EBITDA breakeven by Q3 FY28 (Dec 2027 quarter). In Q2 FY27 InstaHelp lost Rs 174 Cr while the rest of the", BLACK),
    ("business made Rs 30 Cr. What has to be true about InstaHelp losses and core profit for the two to offset by Q3 FY28?", BLACK),
    ("", BLACK),
    ("Tabs", BOLD),
    ("1. Data: six quarters of reported figures from Urban Company's Q2 FY27 shareholder letter, with arithmetic checks.", BLACK),
    ("2. Mgmt_Targets: the InstaHelp unit-economics targets management stated on the Q2 FY27 earnings call.", BLACK),
    ("3. Bridge: projects each segment to Q3/Q4 FY28 (core YoY for seasonality, InstaHelp QoQ), solves the max InstaHelp loss per order for breakeven, and checks it against a straight-line path to FY31.", BLACK),
    ("4. Sensitivity: InstaHelp per-order P&L and a 2-way grid (NOV x paid idle time %).", BLACK),
    ("5. Sim_Results: helpers and utilization per micro-market from the Python simulation (sim/simulate.py).", BLACK),
    ("6. Cost_Curve: order value needed for breakeven from the cost-curve fit (analysis/experience_curve.py).", BLACK),
    ("", BLACK),
    ("Colour legend", BOLD),
    ("Blue text = hard-coded input (reported figure or your assumption). Black = formula. Green = link to another tab.", BLACK),
    ("Yellow fill = assumption YOU should set. Every reported number has a source comment.", BLACK),
    ("", BLACK),
    ("Data status", BOLD),
    ("Quarterly results are reviewed, not audited. Call them 'reported' on slides.", BLACK),
    ("Figures were extracted from the NSE PDFs by a text tool and cross-checked: NTV / orders = NOV, EBITDA / orders = loss per order, and the four segments sum to", BLACK),
    ("consolidated Adj. EBITDA in every quarter (see the Check rows on the Data tab). Still open each PDF once and confirm before publishing.", BLACK),
    ("", BLACK),
    ("Sources", BOLD),
    ("Q2 FY27 shareholder letter (16 Oct 2026): " + LETTER, BLACK),
    ("Q2 FY27 earnings call transcript (16 Oct 2026): " + TRANSCRIPT, BLACK),
]
for i, (t, f) in enumerate(lines, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = f

# ---------------- Data ----------------
d = wb.create_sheet("Data")
setw(d, [52, 11, 11, 11, 11, 11, 11, 60])
d["A1"] = "Reported quarterly figures (Rs Cr unless stated)"; d["A1"].font = TITLE
d["A2"] = "Source: Urban Company Q2 FY27 Shareholders' Letter, key metrics table. Unaudited, reported."; d["A2"].font = NOTE
qs = ["Q1 FY26", "Q2 FY26", "Q3 FY26", "Q4 FY26", "Q1 FY27", "Q2 FY27"]
hdr(d, 4, ["Metric"] + qs + ["Note"])
rows = [
    ("InstaHelp fulfilled orders ('000)", [72, 582, 1607, 2670, 3823, 6227], CR, ""),
    ("InstaHelp NTV", [1, 10, 28, 40, 53, 71], CR, ""),
    ("InstaHelp revenue from operations", [0.2, 1.4, 6.8, 8.9, 11, 21], '#,##0.0', ""),
    ("InstaHelp Net Order Value (Rs per order)", [122, 170, 172, 150, 138, 114], RS, "Letter: NOV fell 138 to 114 'on competitive intensity and introductory pricing for new users'"),
    ("InstaHelp Adj. EBITDA", [-10, -44, -61, -119, -132, -174], CR, ""),
    ("InstaHelp Adj. EBITDA per order (Rs)", [-1374, -760, -381, -447, -346, -279], RS, ""),
    ("India Consumer Services ex-InstaHelp NTV", [816, 762, 781, 808, 1056, 963], CR, ""),
    ("India Consumer Services ex-InstaHelp Adj. EBITDA", [43, 18, 44, 26, 73, 34], CR, ""),
    ("International (UAE & Singapore) Adj. EBITDA", [-3, 0, 4, 4, 3, 5], CR, ""),
    ("Native Adj. EBITDA", [-9, -9, -4, -9, -9, -9], CR, ""),
    ("Consolidated Adj. EBITDA", [21, -35, -17, -98, -65, -144], CR, ""),
    ("Consolidated NTV", [1031, 1030, 1081, 1148, 1465, 1432], CR, ""),
]
r0 = 5
for i, (name, vals, fmt, note) in enumerate(rows):
    r = r0 + i
    d.cell(row=r, column=1, value=name).font = BLACK
    for j, v in enumerate(vals):
        c = d.cell(row=r, column=2 + j, value=v); c.font = BLUE; c.number_format = fmt; c.border = BOX
    d.cell(row=r, column=8, value=note).font = NOTE
    d.cell(row=r, column=2).comment = Comment("Source: UC Q2 FY27 Shareholders' Letter, key metrics table. " + LETTER, "model")
# row map
R = {name: r0 + i for i, (name, *_ ) in enumerate(rows)}
ORD, NTV, NOV, IHE, IHPO, ICS_NTV, ICS, INTL, NAT, CONS = (R["InstaHelp fulfilled orders ('000)"], R["InstaHelp NTV"], R["InstaHelp Net Order Value (Rs per order)"],
    R["InstaHelp Adj. EBITDA"], R["InstaHelp Adj. EBITDA per order (Rs)"], R["India Consumer Services ex-InstaHelp NTV"],
    R["India Consumer Services ex-InstaHelp Adj. EBITDA"], R["International (UAE & Singapore) Adj. EBITDA"], R["Native Adj. EBITDA"], R["Consolidated Adj. EBITDA"])

r = r0 + len(rows) + 1
d.cell(row=r, column=1, value="Derived").font = BOLD
der = [
    ("Ex-InstaHelp Adj. EBITDA (ICS + Intl + Native)", lambda L: f"={L}{ICS}+{L}{INTL}+{L}{NAT}", CR, "Transcript: 'Excluding InstaHelp, adjusted EBITDA was Rs 30 crores' (Q2 FY27)"),
    ("ICS ex-InstaHelp margin (% of NTV)", lambda L: f"=IFERROR({L}{ICS}/{L}{ICS_NTV},0)", PCT, "Q1 strong, Q2 weak in both years: check seasonality before calling it a slowdown"),
    ("InstaHelp orders QoQ growth", lambda L: None, PCT, ""),
    ("InstaHelp loss as % of NTV", lambda L: f"=IFERROR(-{L}{IHE}/{L}{NTV},0)", PCT, "Loss per Rs 1 of order value"),
    ("InstaHelp loss per order / NOV (x)", lambda L: f"=IFERROR(-{L}{IHPO}/{L}{NOV},0)", '0.0"x"', "How many times the order value is lost on each order"),
    ("InstaHelp fully loaded cost per order (Rs) = NOV + loss", lambda L: f"={L}{NOV}-{L}{IHPO}", RS, "Includes payouts, discounts, CAC and overheads in Adj. EBITDA; breakdown not disclosed"),
]
DR = {}
for k, (name, fn, fmt, note) in enumerate(der):
    rr = r + 1 + k; DR[name] = rr
    d.cell(row=rr, column=1, value=name).font = BLACK
    for j in range(6):
        L = get_column_letter(2 + j)
        if name.startswith("InstaHelp orders QoQ"):
            f = None if j == 0 else f"=IFERROR({L}{ORD}/{get_column_letter(1 + j)}{ORD}-1,0)"
        else:
            f = fn(L)
        c = d.cell(row=rr, column=2 + j, value=f); c.font = BLACK; c.number_format = fmt; c.border = BOX
    d.cell(row=rr, column=8, value=note).font = NOTE

r = r + len(der) + 2
d.cell(row=r, column=1, value="Checks (should all be 0 or ~0)").font = BOLD
chk = [
    ("NOV check: NTV x 1e7 / orders x 1e3 - NOV (Rs)", lambda L: f"=ROUND({L}{NTV}*10000/{L}{ORD}-{L}{NOV},0)", "Small gaps come from NTV rounded to Rs Cr"),
    ("Loss/order check: EBITDA x 1e4 / orders - reported (Rs)", lambda L: f"=ROUND({L}{IHE}*10000/{L}{ORD}-{L}{IHPO},0)", "Small gaps come from EBITDA rounded to Rs Cr"),
    ("Segments sum - consolidated (Rs Cr)", lambda L: f"={L}{ICS}+{L}{INTL}+{L}{NAT}+{L}{IHE}-{L}{CONS}", "Must be 0: confirms the four segments are the full consolidated picture"),
]
for k, (name, fn, note) in enumerate(chk):
    rr = r + 1 + k
    d.cell(row=rr, column=1, value=name).font = BLACK
    for j in range(6):
        L = get_column_letter(2 + j)
        c = d.cell(row=rr, column=2 + j, value=fn(L)); c.font = BLACK; c.number_format = '#,##0;(#,##0);0'; c.fill = GREY; c.border = BOX
    d.cell(row=rr, column=8, value=note).font = NOTE
d.freeze_panes = "B5"

# ---------------- Mgmt_Targets ----------------
m = wb.create_sheet("Mgmt_Targets")
setw(m, [46, 14, 90])
m["A1"] = "What management says InstaHelp needs (Q2 FY27 earnings call)"; m["A1"].font = TITLE
m["A2"] = "Quotes extracted from the NSE transcript by a text tool; confirm each against the PDF and add the page number before using on a slide."; m["A2"].font = NOTE
hdr(m, 4, ["Item", "Value", "Quote (Abhiraj Singh Bhal, CEO, unless stated)"])
mt = [
    ("Target price per hour (Rs)", 200, '"we will need the pricing to reach roughly about Rs 200 an hour"', RS),
    ("Target net order value (Rs)", 300, '"and the net order value to reach roughly about Rs 300"', RS),
    ("Average order duration (hours)", 1.5, '"given the average order is about one-and-a-half hours"', '0.0'),
    ("Payout to worker per utilized hour (Rs)", 150, '"you need about Rs 150 an hour of payout for every utilized hour to the gig worker"', RS),
    ("InstaHelp standalone breakeven", "FY31", '"our break-even target for InstaHelp is as far out as FY31, so we\'re in no rush"', None),
    ("Consolidated Adj. EBITDA breakeven", "Q3 FY28", '"we believe we are firmly on track to achieve our adjusted EBITDA breakeven goal by Q3 FY28"', None),
]
MR = {}
for k, (name, v, q, fmt) in enumerate(mt):
    rr = 5 + k; MR[name] = rr
    m.cell(row=rr, column=1, value=name).font = BLACK
    c = m.cell(row=rr, column=2, value=v); c.font = BLUE; c.border = BOX
    if fmt: c.number_format = fmt
    c.comment = Comment("Source: UC Q2 FY27 earnings call transcript, 16 Oct 2026. " + TRANSCRIPT, "model")
    m.cell(row=rr, column=3, value=q).font = NOTE
rr = 5 + len(mt) + 1
m.cell(row=rr, column=1, value="Implied by management's targets").font = BOLD
imp = [
    ("Gap: target NOV / current NOV (x)", f"=B{MR['Target net order value (Rs)']}/Data!G{NOV}", '0.0"x"', "Current = Q2 FY27 reported NOV"),
    ("Revenue per order at target (Rs)", f"=B{MR['Target price per hour (Rs)']}*B{MR['Average order duration (hours)']}", RS, "Price/hour x hours per order"),
    ("Worker payout per order at target (Rs)", f"=B{MR['Payout to worker per utilized hour (Rs)']}*B{MR['Average order duration (hours)']}", RS, "Payout/utilized hour x hours per order"),
    ("Left for all other costs per order (Rs)", f"=B{rr+2}-B{rr+3}", RS, "Must cover idle time, travel, support, CAC, tech for InstaHelp to reach 0"),
]
for k, (name, f, fmt, note) in enumerate(imp):
    r2 = rr + 1 + k
    m.cell(row=r2, column=1, value=name).font = BLACK
    c = m.cell(row=r2, column=2, value=f); c.font = BLACK; c.number_format = fmt; c.border = BOX
    m.cell(row=r2, column=3, value=note).font = NOTE

# ---------------- Bridge ----------------
b = wb.create_sheet("Bridge")
setw(b, [50, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 60])
b["A1"] = "Consolidated breakeven bridge to Q3 FY28 (and Q4 FY28)"; b["A1"].font = TITLE
b["A2"] = "Ex-InstaHelp segments are projected YoY on the same quarter last year (the core business is seasonal: Q1/Q3 strong, Q2/Q4 weak). InstaHelp is projected QoQ."; b["A2"].font = NOTE
b["A3"] = "Set the yellow levers. Everything else is a formula. Breakeven = ex-InstaHelp profit >= InstaHelp loss."; b["A3"].font = NOTE
b["A5"] = "Levers (your assumptions)"; b["A5"].font = BOLD
levers = [
    ("Core India ex-InstaHelp Adj. EBITDA, YoY growth", 0.40, PCT, "Q2 FY27 vs Q2 FY26: 18 to 34 Cr. Q1: 43 to 73 Cr. Test 10% to 60%."),
    ("International Adj. EBITDA, YoY growth", 0.30, PCT, "Small base (Rs 3-5 Cr). Test 0% to 50%."),
    ("Native Adj. EBITDA per quarter (Rs Cr)", -9, CR, "Flat at Rs -9 Cr in 5 of 6 quarters."),
    ("InstaHelp orders, QoQ growth", 0.25, PCT, "63% in Q2 FY27, 43% in Q1 FY27. NOT independent of NOV: higher prices likely slow orders."),
    ("InstaHelp loss per order, QoQ change", -0.15, PCT, "-19% in Q2 FY27, -23% in Q1 FY27."),
]
LV = {}
for k, (name, v, fmt, note) in enumerate(levers):
    rr = 6 + k; LV[k] = f"$B${rr}"
    b.cell(row=rr, column=1, value=name).font = BLACK
    c = b.cell(row=rr, column=2, value=v); c.font = BLUE; c.fill = YELLOW; c.number_format = fmt; c.border = BOX
    b.cell(row=rr, column=12, value=note).font = NOTE

# columns: Q3 FY26 A, Q4 FY26 A, Q1 FY27 A, Q2 FY27 A, then Q3 FY27..Q4 FY28 projected
cols = ["Q3 FY26 A", "Q4 FY26 A", "Q1 FY27 A", "Q2 FY27 A", "Q3 FY27", "Q4 FY27", "Q1 FY28", "Q2 FY28", "Q3 FY28", "Q4 FY28"]
HR = 13
hdr(b, HR, ["Rs Cr unless stated"] + cols)
names = ["Core India ex-InstaHelp Adj. EBITDA", "International Adj. EBITDA", "Native Adj. EBITDA", "Ex-InstaHelp Adj. EBITDA",
         "InstaHelp orders ('000)", "InstaHelp loss per order (Rs)", "InstaHelp Adj. EBITDA",
         "Consolidated Adj. EBITDA", "Max InstaHelp loss per order to break even (Rs)"]
for k, n in enumerate(names):
    b.cell(row=HR + 1 + k, column=1, value=n).font = BOLD if n.startswith("Consolidated") else BLACK
rCORE, rINT, rNAT, rEX, rORD, rLPO, rIH, rCON, rMAX = range(HR + 1, HR + 10)
datacol = {0: "D", 1: "E", 2: "F", 3: "G"}  # Data tab Q3 FY26..Q2 FY27
for j in range(10):
    L = get_column_letter(2 + j)
    if j < 4:
        D = datacol[j]
        b[f"{L}{rCORE}"] = f"=Data!{D}{ICS}"; b[f"{L}{rINT}"] = f"=Data!{D}{INTL}"; b[f"{L}{rNAT}"] = f"=Data!{D}{NAT}"
        b[f"{L}{rORD}"] = f"=Data!{D}{ORD}"; b[f"{L}{rLPO}"] = f"=-Data!{D}{IHPO}"
        for rr in (rCORE, rINT, rNAT, rORD, rLPO): b[f"{L}{rr}"].font = GREEN
    else:
        Y = get_column_letter(2 + j - 4)  # same quarter last year
        P = get_column_letter(1 + j)
        b[f"{L}{rCORE}"] = f"={Y}{rCORE}*(1+{LV[0]})"
        b[f"{L}{rINT}"] = f"={Y}{rINT}*(1+{LV[1]})"
        b[f"{L}{rNAT}"] = f"={LV[2]}"
        b[f"{L}{rORD}"] = f"={P}{rORD}*(1+{LV[3]})"
        b[f"{L}{rLPO}"] = f"={P}{rLPO}*(1+{LV[4]})"
        for rr in (rCORE, rINT, rNAT, rORD, rLPO): b[f"{L}{rr}"].font = BLACK
    b[f"{L}{rEX}"] = f"={L}{rCORE}+{L}{rINT}+{L}{rNAT}"
    b[f"{L}{rIH}"] = f"=-{L}{rORD}*{L}{rLPO}/10000"
    b[f"{L}{rCON}"] = f"={L}{rEX}+{L}{rIH}"
    b[f"{L}{rMAX}"] = f"=IFERROR(MAX(0,{L}{rEX})*10000/{L}{rORD},0)"
    for rr, fmt in zip(range(HR + 1, HR + 10), [CR, CR, CR, CR, CR, RS, CR, CR, RS]):
        c = b[f"{L}{rr}"]; c.number_format = fmt; c.border = BOX
        if rr in (rEX, rIH, rMAX): c.font = BLACK
        if rr == rCON: c.font = BOLD
    if j >= 4:
        for rr in range(HR + 1, HR + 10): b[f"{L}{rr}"].fill = GREY
b.cell(row=rLPO, column=12, value="Positive number = Rs lost per order").font = NOTE
b.cell(row=rMAX, column=12, value="Ex-InstaHelp profit spread across InstaHelp orders").font = NOTE

R0 = HR + 11
b.cell(row=R0, column=1, value="Readout").font = BOLD
ro = [
    ("Q3 FY28 consolidated Adj. EBITDA (Rs Cr)", "=J21".replace("J21", f"J{rCON}"), CR),
    ("Breaks even in Q3 FY28?", f'=IF(J{rCON}>=0,"Yes","No")', None),
    ("Q4 FY28 consolidated Adj. EBITDA (Rs Cr): does it hold after the seasonal peak?", f"=K{rCON}", CR),
    ("Q3 FY28 loss per order assumed (Rs)", f"=J{rLPO}", RS),
    ("Q3 FY28 max loss per order allowed (Rs)", f"=J{rMAX}", RS),
]
for k, (n, f, fmt) in enumerate(ro):
    rr = R0 + 1 + k
    b.cell(row=rr, column=1, value=n).font = BLACK
    c = b.cell(row=rr, column=2, value=f); c.font = BOLD; c.border = BOX
    if fmt: c.number_format = fmt

G0 = R0 + 8
b.cell(row=G0, column=1, value="FY31 glidepath check").font = BOLD
b.cell(row=G0 + 1, column=1, value="Quarters from Q2 FY27 to Q1 FY31 (management: InstaHelp breakeven 'as far out as FY31')").font = BLACK
c = b.cell(row=G0 + 1, column=2, value=15); c.font = BLUE; c.fill = YELLOW; c.border = BOX
b.cell(row=G0 + 1, column=12, value="ASSUMPTION: reads 'FY31' as early FY31. Change if you read it as end of FY31 (18 quarters).").font = NOTE
b.cell(row=G0 + 2, column=1, value="Loss per order in Q3 FY28 on a straight line from Rs 279 to Rs 0 (Rs)").font = BLACK
c = b.cell(row=G0 + 2, column=2, value=f"=E{rLPO}*(1-5/B{G0+1})"); c.number_format = RS; c.border = BOX; c.font = BLACK
b.cell(row=G0 + 3, column=1, value="Gap vs max allowed for consolidated breakeven in Q3 FY28 (Rs per order)").font = BOLD
c = b.cell(row=G0 + 3, column=2, value=f"=B{G0+2}-J{rMAX}"); c.number_format = RS; c.border = BOX; c.font = BOLD
b.cell(row=G0 + 3, column=12, value="Positive = a straight-line path to FY31 is NOT enough for Q3 FY28; the drop has to be front-loaded").font = NOTE

S0 = G0 + 6
b.cell(row=S0, column=1, value="Q3 FY28 consolidated Adj. EBITDA (Rs Cr): InstaHelp order growth (rows) x loss-per-order change (columns)").font = BOLD
b.cell(row=S0 + 1, column=1, value="Uses the ex-InstaHelp profit above; only the two InstaHelp levers vary").font = NOTE
lchg = [-0.10, -0.15, -0.20, -0.25, -0.30, -0.35]
ogr = [0.10, 0.15, 0.25, 0.35, 0.45]
c = b.cell(row=S0 + 2, column=1, value="Orders QoQ \\ loss/order QoQ"); c.font = HDR_FONT; c.fill = HDR_FILL
for jj, v in enumerate(lchg):
    c = b.cell(row=S0 + 2, column=2 + jj, value=v); c.font = HDR_FONT; c.fill = HDR_FILL; c.number_format = '0%'
for ii, g in enumerate(ogr):
    rr = S0 + 3 + ii
    c = b.cell(row=rr, column=1, value=g); c.font = BLUE; c.number_format = '0%'; c.border = BOX
    for jj in range(len(lchg)):
        L = get_column_letter(2 + jj)
        f = f"=$J${rEX}-$E${rORD}*(1+$A{rr})^5*$E${rLPO}*(1+{L}${S0+2})^5/10000"
        cc = b.cell(row=rr, column=2 + jj, value=f); cc.number_format = CR; cc.border = BOX; cc.font = BLACK
rng = f"B{S0+3}:{get_column_letter(1+len(lchg))}{S0+2+len(ogr)}"
b.conditional_formatting.add(rng, CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="F4CCCC")))
b.conditional_formatting.add(rng, CellIsRule(operator="greaterThanOrEqual", formula=["0"], fill=PatternFill("solid", fgColor="D9EAD3")))
b.cell(row=S0 + 3 + len(ogr), column=1, value="Green = breaks even in Q3 FY28. Note: faster order growth makes breakeven HARDER unless loss per order falls fast.").font = NOTE

b.conditional_formatting.add(f"B{rCON}:K{rCON}", CellIsRule(operator="lessThan", formula=["0"], font=Font(name=F, bold=True, color="C00000")))

# ---------------- Sensitivity ----------------
s = wb.create_sheet("Sensitivity")
setw(s, [44, 12, 12, 12, 12, 12, 12, 12, 50])
s["A1"] = "InstaHelp per-order P&L and sensitivity"; s["A1"].font = TITLE
s["A2"] = "Simple per-order contribution. Yellow cells are your assumptions; label any you can't source as assumptions on the slide."; s["A2"].font = NOTE
s["A4"] = "Inputs"; s["A4"].font = BOLD
ins = [
    ("Net order value (Rs)", f"=Data!G{NOV}", RS, "Linked: Q2 FY27 reported NOV", False),
    ("Hours per order", f"=Mgmt_Targets!B{MR['Average order duration (hours)']}", '0.0', "Linked: CEO said ~1.5 hours", False),
    ("Worker payout per utilized hour (Rs)", f"=Mgmt_Targets!B{MR['Payout to worker per utilized hour (Rs)']}", RS, "Linked: CEO said ~Rs 150 at target. Today's actual payout is not disclosed.", False),
    ("Paid idle time as % of utilized time", 0.20, PCT, "ASSUMPTION: only if idle time is paid (not disclosed). Simulation range: see Sim_Results, column G.", True),
    ("Other variable cost per order (Rs)", 40, RS, "ASSUMPTION: travel, support, payment fees, insurance. Not disclosed.", True),
]
SI = {}
for k, (name, v, fmt, note, yl) in enumerate(ins):
    rr = 5 + k; SI[k] = rr
    s.cell(row=rr, column=1, value=name).font = BLACK
    c = s.cell(row=rr, column=2, value=v); c.number_format = fmt; c.border = BOX
    c.font = BLUE if yl else GREEN
    if yl: c.fill = YELLOW
    s.cell(row=rr, column=9, value=note).font = NOTE
s["A11"] = "Per-order P&L (Rs)"; s["A11"].font = BOLD
pl = [
    ("Net order value", "=B5"),
    ("Worker payout for utilized time", "=-B7*B6"),
    ("Paid idle time", "=-B7*B6*B8"),
    ("Other variable cost", "=-B9"),
    ("Contribution per order", "=SUM(B12:B15)"),
]
for k, (name, f) in enumerate(pl):
    rr = 12 + k
    s.cell(row=rr, column=1, value=name).font = BOLD if k == 4 else BLACK
    c = s.cell(row=rr, column=2, value=f); c.number_format = RS; c.border = BOX; c.font = BOLD if k == 4 else BLACK
s["I17"] = "NOV and order volume are linked: raising NOV toward Rs 300 will likely slow order growth. This grid does not model that."; s["I17"].font = NOTE
s["I16"] = "Compare with reported Adj. EBITDA per order (Rs -279), which also carries fixed costs, marketing and discounts"; s["I16"].font = NOTE

s["A19"] = "Contribution per order (Rs): NOV (rows) x paid idle % (columns)"; s["A19"].font = BOLD
idle = [0, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0]
novs = [114, 150, 200, 250, 300, 350]
s["A20"] = "NOV \\ paid idle %"; s["A20"].font = HDR_FONT; s["A20"].fill = HDR_FILL
for j, v in enumerate(idle):
    c = s.cell(row=20, column=2 + j, value=v); c.font = HDR_FONT; c.fill = HDR_FILL; c.number_format = '0%'
for i, nv in enumerate(novs):
    rr = 21 + i
    c = s.cell(row=rr, column=1, value=nv); c.font = BLUE; c.number_format = RS; c.border = BOX
    for j in range(len(idle)):
        L = get_column_letter(2 + j)
        f = f"=$A{rr}-$B$7*$B$6*(1+{L}$20)-$B$9"
        cc = s.cell(row=rr, column=2 + j, value=f); cc.number_format = RS; cc.border = BOX; cc.font = BLACK
s["A28"] = "Rows 114 = today's reported NOV; 300 = management's target NOV. Payout, hours and other cost come from the inputs above."; s["A28"].font = NOTE

from openpyxl.formatting.rule import CellIsRule
s.conditional_formatting.add("B21:H26", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="F4CCCC")))
s.conditional_formatting.add("B21:H26", CellIsRule(operator="greaterThanOrEqual", formula=["0"], fill=PatternFill("solid", fgColor="D9EAD3")))


# ---------------- Sim_Results ----------------
import csv as _csv
sr = wb.create_sheet("Sim_Results")
setw(sr, [16, 14, 10, 12, 12, 12, 18, 18])
sr["A1"] = "Micro-market simulation results (from sim/simulate.py)"; sr["A1"].font = TITLE
sr["A2"] = "Simulated, not reported data. 1.5-hour jobs (CEO); demand shape, micro-market size, travel time and 90% on-time target are assumptions. Re-run the script and paste new values if you change them."; sr["A2"].font = NOTE
cols = ["orders_per_day", "demand", "sla_min", "min_helpers", "on_time_share", "utilization", "idle_hours_per_busy_hour", "orders_served_per_helper_day"]
hdr(sr, 4, ["Orders/day", "Demand", "Promise (min)", "Min helpers", "On time", "Utilization", "Idle hrs per busy hr", "Orders per helper/day"])
with open(os.path.join(HERE, "..", "sim", "results.csv")) as f:
    for i, row in enumerate(_csv.DictReader(f)):
        for j, k in enumerate(cols):
            v = row[k]
            try: v = float(v) if "." in v else int(v)
            except ValueError: pass
            c = sr.cell(row=5 + i, column=1 + j, value=v); c.font = BLUE; c.border = BOX
            if k in ("on_time_share", "utilization"): c.number_format = '0%'
            if k == "idle_hours_per_busy_hour": c.number_format = '0.00'
sr["A24"] = "Use 'Idle hrs per busy hr' as Sensitivity > Paid idle time % (e.g. 0.75 = 75%) if you assume idle time is paid."; sr["A24"].font = NOTE

# ---------------- Cost_Curve ----------------
cc = wb.create_sheet("Cost_Curve")
setw(cc, [30, 12, 12, 14, 14, 14, 14, 14, 16, 16])
cc["A1"] = "Cost curve: order value (NOV) needed for Q3 FY28 breakeven (from analysis/experience_curve.py)"; cc["A1"].font = TITLE
cc["A2"] = "Fully loaded cost per order = NOV + loss per order, fitted log-log on cumulative orders. Indicative: six quarters of data. Ex-InstaHelp profit Rs 84 Cr from the Bridge base case."; cc["A2"].font = NOTE
hdr(cc, 4, ["Fit", "Cost drop per doubling", "R2", "Orders QoQ", "Q3 FY28 orders ('000)", "Q3 FY28 cost/order (Rs)", "Max loss/order (Rs)", "NOV needed (Rs)", "Loss/order at Rs 114", "InstaHelp loss at Rs 114 (Rs Cr)"])
with open(os.path.join(HERE, "..", "analysis", "experience_curve_results.csv")) as f:
    for i, row in enumerate(_csv.DictReader(f)):
        vals = [row["fit"], float(row["cost_drop_per_doubling"]), float(row["r2"]), float(row["order_growth_qoq"]), int(row["q3fy28_orders_000"]),
                int(row["q3fy28_cost_per_order"]), int(row["max_loss_per_order"]), int(row["nov_needed"]), int(row["loss_per_order_at_nov_114"]), int(row["instahelp_loss_cr_at_nov_114"])]
        fmts = [None, '0.0%', '0.00', '0%', CR, RS, RS, RS, RS, CR]
        for j, (v, fm) in enumerate(zip(vals, fmts)):
            c = cc.cell(row=5 + i, column=1 + j, value=v); c.font = BLUE; c.border = BOX
            if fm: c.number_format = fm
cc["A12"] = "Read: across both fits and 15-35% order growth, breakeven needs NOV of about Rs 220-270, vs Rs 114 in Q2 FY27."; cc["A12"].font = NOTE

for wsx in wb.worksheets:
    wsx.sheet_view.showGridLines = False

wb.save(os.path.join(HERE, "InstaHelp_Breakeven_Model.xlsx"))
print("saved")
