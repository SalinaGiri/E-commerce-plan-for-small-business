"""Build StudentID_Name_Calculations.xlsx with live formulas.
Every number on every calculation sheet refers back to the Inputs sheet."""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = sys.argv[1]
wb = Workbook()

BOLD = Font(bold=True)
HDR_FILL = PatternFill("solid", fgColor="DDE4EE")
INPUT_FILL = PatternFill("solid", fgColor="FFF4D6")
ASSUME_FILL = PatternFill("solid", fgColor="E8F3E8")
RESULT_FILL = PatternFill("solid", fgColor="EAF1FB")
THIN = Side(style="thin", color="B0B7C3")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
INT = '#,##0'
DEC2 = '#,##0.00'
PCT = '0.0%'


def header(ws, row, values, widths=None):
    for i, v in enumerate(values, 1):
        c = ws.cell(row=row, column=i, value=v)
        c.font = BOLD
        c.fill = HDR_FILL
        c.border = BOX
        c.alignment = WRAP
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w


def title(ws, text, note=None):
    ws["A1"] = text
    ws["A1"].font = Font(bold=True, size=14)
    if note:
        ws["A2"] = note
        ws["A2"].alignment = Alignment(wrap_text=False)
        ws["A2"].font = Font(italic=True, color="555555")


# ---------------------------------------------------------------- Inputs
inp = wb.active
inp.title = "Inputs"
title(inp, "Inputs: every case figure in its own cell",
      "Yellow = teaching data copied from Appendix 1 or 2 (do not change). Green = own assumption, labelled. All other sheets refer to these cells.")
header(inp, 4, ["Key", "Item", "Value", "Unit", "Source / type"], [16, 58, 12, 26, 44])

A1_1 = "Appendix 1, s.1 (teaching data)"
A1_2 = "Appendix 1, s.2 (teaching data)"
A1_3 = "Appendix 1, s.3 (teaching data)"
A2_1 = "Appendix 2, s.1 (teaching data)"
A2_2 = "Appendix 2, s.2 (teaching data)"
A2_3 = "Appendix 2, s.3 (teaching data)"
OWN = "Own assumption (labelled; does not change case data)"

rows = [
    ("SECTION", "Common assumptions"),
    ("price", "Selling price per order (one item per order)", 120, "CNY per order", A1_1),
    ("cost", "Product purchase cost per item", 55, "CNY per item", A1_1),
    ("orders_n", "Orders in a normal month", 1800, "orders per month", A1_1),
    ("orders_p", "Orders in a peak month", 2700, "orders per month", A1_1),
    ("wdays", "Working days per month (demand evenly spread)", 20, "working days per month", A1_1),
    ("other_fixed", "Other fixed operating costs (3 core staff, routine admin)", 6000, "CNY per month", A1_1),
    ("budget", "One-time setup budget (cumulative, all three months)", 18000, "CNY", A1_1),
    ("SECTION", "Sales channels"),
    ("pl_setup", "Platform store: setup", 1000, "CNY one-time", A1_2),
    ("pl_fixed", "Platform store: monthly fixed fee", 800, "CNY per month", A1_2),
    ("pl_comm", "Platform store: commission on platform sales value", 0.03, "% of sales value", A1_2),
    ("pl_share", "Platform store: share of orders through platform", 1.0, "% of orders", A1_2),
    ("web_setup", "Independent website: setup", 6000, "CNY one-time", A1_2),
    ("web_fixed", "Independent website: monthly fixed fee", 6000, "CNY per month", A1_2),
    ("web_comm", "Independent website: commission", 0.0, "% of sales value", A1_2),
    ("web_share", "Independent website: share of orders through platform", 0.0, "% of orders", A1_2),
    ("cb_setup", "Combined channels: setup", 7000, "CNY one-time", A1_2),
    ("cb_fixed", "Combined channels: monthly fixed fee", 6800, "CNY per month", A1_2),
    ("cb_comm", "Combined channels: commission on platform sales value only", 0.03, "% of platform sales value", A1_2),
    ("cb_share", "Combined channels: share of orders through platform", 0.60, "% of orders", A1_2),
    ("cb_web", "Combined channels: share of orders through own website", 0.40, "% of orders", A1_2),
    ("SECTION", "Payment services"),
    ("pa_act", "Service A: activation fee", 1200, "CNY one-time", A1_3),
    ("pa_pct", "Service A: fee per successful capture, % of order value", 0.010, "% of order value", A1_3),
    ("pa_fix", "Service A: fee per successful capture, fixed part", 0.50, "CNY per capture", A1_3),
    ("pa_days", "Service A: payout timing after capture", 3, "working days", A1_3),
    ("pb_act", "Service B: activation fee", 500, "CNY one-time", A1_3),
    ("pb_pct", "Service B: fee per successful capture, % of order value", 0.018, "% of order value", A1_3),
    ("pb_fix", "Service B: fee per successful capture, fixed part", 0.0, "CNY per capture", A1_3),
    ("pb_days", "Service B: payout timing after capture", 1, "working days", A1_3),
    ("SECTION", "Logistics arrangements"),
    ("ih_setup", "In-house warehouse: setup", 3000, "CNY one-time", A2_1),
    ("ih_fixed", "In-house warehouse: monthly fixed fee (warehouse + labour)", 4500, "CNY per month", A2_1),
    ("ih_per", "In-house warehouse: per-order fee (packaging + delivery)", 6, "CNY per order", A2_1),
    ("ec_setup", "Economy 3PL: setup", 1500, "CNY one-time", A2_1),
    ("ec_fixed", "Economy 3PL: monthly fixed fee", 700, "CNY per month", A2_1),
    ("ec_per", "Economy 3PL: per-order fee", 8, "CNY per order", A2_1),
    ("ec_cap", "Economy 3PL: capacity", 110, "orders per working day", A2_1),
    ("ex_setup", "Express 3PL: setup", 2000, "CNY one-time", A2_1),
    ("ex_fixed", "Express 3PL: monthly fixed fee", 1000, "CNY per month", A2_1),
    ("ex_per", "Express 3PL: per-order fee", 11, "CNY per order", A2_1),
    ("ex_cap", "Express 3PL: capacity", 160, "orders per working day", A2_1),
    ("SECTION", "In-house stages and upgrades"),
    ("pick0", "Initial picking capacity", 120, "orders per working day", A2_1),
    ("pack0", "Initial packing capacity", 80, "orders per working day", A2_1),
    ("disp0", "Initial dispatch capacity", 150, "orders per working day", A2_1),
    ("pack_up", "Packing upgrade: packing capacity after upgrade", 140, "orders per working day", A2_1),
    ("pack_up_s", "Packing upgrade: extra setup", 2000, "CNY one-time", A2_1),
    ("pack_up_m", "Packing upgrade: extra monthly fixed fee", 1200, "CNY per month", A2_1),
    ("pick_up", "Picking upgrade: picking capacity after upgrade", 180, "orders per working day", A2_1),
    ("pick_up_s", "Picking upgrade: extra setup", 1500, "CNY one-time", A2_1),
    ("pick_up_m", "Picking upgrade: extra monthly fixed fee", 800, "CNY per month", A2_1),
    ("SECTION", "Starting stock and replenishment"),
    ("phys", "Physical stock on hand", 450, "items", A2_2),
    ("reserved", "Reserved for earlier orders", 90, "items", A2_2),
    ("hold", "Damaged and on hold (no overlap with reserved)", 10, "items", A2_2),
    ("incoming", "Incoming stock available immediately", 0, "items", A2_2),
    ("lead", "Replenishment lead time (usable before work on day lead+1)", 3, "full working days", A2_2),
    ("SECTION", "Optional tools"),
    ("int_s", "Order-inventory data integration: setup", 4000, "CNY one-time", A2_3),
    ("int_m", "Order-inventory data integration: monthly fee", 500, "CNY per month", A2_3),
    ("bar_s", "Barcode scanning: setup", 2500, "CNY one-time", A2_3),
    ("bar_m", "Barcode scanning: monthly fee", 100, "CNY per month", A2_3),
    ("sec_s", "Account, logging and backup package: setup", 3000, "CNY one-time", A2_3),
    ("sec_m", "Account, logging and backup package: monthly fee", 300, "CNY per month", A2_3),
    ("trn_s", "Staff training and process drill: setup", 1500, "CNY one-time", A2_3),
    ("trn_m", "Staff training and process drill: monthly fee", 0, "CNY per month", A2_3),
    ("SECTION", "Own assumptions (replenishment policy)"),
    ("cycle", "Replenishment order quantity covers this many working days of demand", 5, "working days", OWN),
    ("safety", "Safety stock held above lead-time demand", 1, "working days of demand", OWN),
]

R = {}  # key -> absolute reference like Inputs!$C$6
r = 5
for row in rows:
    if row[0] == "SECTION":
        c = inp.cell(row=r, column=1, value=row[1])
        c.font = Font(bold=True, color="1F3A5F")
        r += 1
        continue
    key, label, val, unit, src = row
    inp.cell(row=r, column=1, value=key)
    inp.cell(row=r, column=2, value=label)
    vc = inp.cell(row=r, column=3, value=val)
    vc.fill = ASSUME_FILL if src == OWN else INPUT_FILL
    if "%" in unit:
        vc.number_format = PCT
    elif isinstance(val, float) and not float(val).is_integer():
        vc.number_format = DEC2
    else:
        vc.number_format = INT
    inp.cell(row=r, column=4, value=unit)
    inp.cell(row=r, column=5, value=src)
    for col in range(1, 6):
        inp.cell(row=r, column=col).border = BOX
    R[key] = f"Inputs!$C${r}"
    r += 1
inp.freeze_panes = "A5"


def put(ws, row, label, formula, unit="", note="", fmt=INT, result=False):
    """Write a labelled calculation row: A label, B formula/value, C unit, D formula text / note."""
    ws.cell(row=row, column=1, value=label).alignment = WRAP
    c = ws.cell(row=row, column=2, value=formula)
    c.number_format = fmt
    if result:
        c.fill = RESULT_FILL
        c.font = BOLD
    ws.cell(row=row, column=3, value=unit)
    ws.cell(row=row, column=4, value=note).alignment = WRAP
    for col in range(1, 5):
        ws.cell(row=row, column=col).border = BOX
    return f"{ws.title}!$B${row}"


# ---------------------------------------------------------------- Payment
pay = wb.create_sheet("Payment")
title(pay, "Payment service comparison (Task 3)", "Fee per successful capture = % x order value + fixed part. One successful capture per completed order (Appendix 1).")
header(pay, 4, ["Measure", "Service A", "Service B", "Difference (B - A)", "Unit", "Formula"], [52, 14, 14, 18, 26, 60])
prow = 5
P = {}


def pay_row(key, label, fa, fb, unit, ftxt, fmt=INT):
    global prow
    pay.cell(row=prow, column=1, value=label)
    a = pay.cell(row=prow, column=2, value=fa); a.number_format = fmt
    b = pay.cell(row=prow, column=3, value=fb); b.number_format = fmt
    d = pay.cell(row=prow, column=4, value=f"=C{prow}-B{prow}"); d.number_format = fmt
    pay.cell(row=prow, column=5, value=unit)
    pay.cell(row=prow, column=6, value=ftxt).alignment = WRAP
    for col in range(1, 7):
        pay.cell(row=prow, column=col).border = BOX
    P[key] = (f"Payment!$B${prow}", f"Payment!$C${prow}")
    prow += 1


pay_row("act", "Activation fee (uses setup budget)", f"={R['pa_act']}", f"={R['pb_act']}", "CNY one-time", "Appendix 1 s.3")
pay_row("fee", "Fee per successful capture (CNY 120 order)", f"=ROUND({R['pa_pct']}*{R['price']}+{R['pa_fix']},2)", f"=ROUND({R['pb_pct']}*{R['price']}+{R['pb_fix']},2)", "CNY per order", "A: 1.0% x 120 + 0.50 ; B: 1.8% x 120 + 0", DEC2)
pay_row("mn", "Monthly processing fees, normal month", f"=B6*{R['orders_n']}", f"=C6*{R['orders_n']}", "CNY per month", "fee per order x 1,800 orders")
pay_row("mp", "Monthly processing fees, peak month", f"=B6*{R['orders_p']}", f"=C6*{R['orders_p']}", "CNY per month", "fee per order x 2,700 orders")
pay_row("tot3", "Three normal months: activation + fees", "=B5+3*B7", "=C5+3*C7", "CNY", "activation + 3 x normal-month fees")
pay_row("days", "Payout timing after capture", f"={R['pa_days']}", f"={R['pb_days']}", "working days", "Appendix 1 s.3")
pay_row("dayrev", "Captured sales value per working day, normal", f"={R['orders_n']}/{R['wdays']}*{R['price']}", f"={R['orders_n']}/{R['wdays']}*{R['price']}", "CNY per working day", "90 orders x CNY 120")
pay_row("floatn", "Captured cash waiting for payout, normal (steady state)", "=B10*B11", "=C10*C11", "CNY", "payout days x daily captured value")
pay_row("dayrevp", "Captured sales value per working day, peak", f"={R['orders_p']}/{R['wdays']}*{R['price']}", f"={R['orders_p']}/{R['wdays']}*{R['price']}", "CNY per working day", "135 orders x CNY 120")
pay_row("floatp", "Captured cash waiting for payout, peak (steady state)", "=B10*B13", "=C10*C13", "CNY", "payout days x daily captured value")
pay.cell(row=prow + 1, column=1, value="Months of normal-month fee saving (A vs B) needed to recover A's higher activation fee").alignment = WRAP
be = pay.cell(row=prow + 1, column=2, value="=(B5-C5)/(C7-B7)"); be.number_format = DEC2; be.fill = RESULT_FILL
pay.cell(row=prow + 1, column=5, value="months")
pay.cell(row=prow + 1, column=6, value="(activation A - activation B) / (monthly fee B - monthly fee A)")
P["breakeven"] = f"Payment!$B${prow + 1}"

# ---------------------------------------------------------------- Options (channel + logistics for all choices)
opt = wb.create_sheet("Options")
title(opt, "Option comparison: channel fees and logistics costs (Tasks 1 and 4)", "Same total order forecast for every channel (Appendix 1). Commission only on platform sales value.")
header(opt, 4, ["Channel arrangement", "Setup (CNY)", "Platform sales value, normal (CNY)", "Channel fees, normal (CNY/month)", "Platform sales value, peak (CNY)", "Channel fees, peak (CNY/month)", "Formula"], [30, 12, 18, 18, 18, 18, 62])
O = {}
for i, (name, k) in enumerate([("Platform store", "pl"), ("Independent website", "web"), ("Combined channels (60/40)", "cb")]):
    rr = 5 + i
    opt.cell(row=rr, column=1, value=name)
    opt.cell(row=rr, column=2, value=f"={R[k + '_setup']}")
    opt.cell(row=rr, column=3, value=f"={R['orders_n']}*{R['price']}*{R[k + '_share']}")
    opt.cell(row=rr, column=4, value=f"={R[k + '_fixed']}+{R[k + '_comm']}*C{rr}")
    opt.cell(row=rr, column=5, value=f"={R['orders_p']}*{R['price']}*{R[k + '_share']}")
    opt.cell(row=rr, column=6, value=f"={R[k + '_fixed']}+{R[k + '_comm']}*E{rr}")
    opt.cell(row=rr, column=7, value="monthly fixed fee + commission rate x (orders x price x platform share)")
    for col in range(1, 8):
        opt.cell(row=rr, column=col).border = BOX
        if 2 <= col <= 6:
            opt.cell(row=rr, column=col).number_format = INT
    O[k] = rr
    h = opt.cell(row=rr, column=8, value=f"=B{rr}+3*D{rr}"); h.number_format = INT; h.border = BOX
c = opt.cell(row=4, column=8, value="Three normal months: setup + 3 x channel fees (CNY)"); c.font = BOLD; c.fill = HDR_FILL; c.border = BOX; c.alignment = WRAP
opt.cell(row=8, column=1, value="Website vs platform: months to recover extra setup from lower monthly fees")
pb = opt.cell(row=8, column=2, value="=(B6-B5)/(D5-D6)"); pb.number_format = DEC2; pb.fill = RESULT_FILL
opt.cell(row=8, column=7, value="(website setup - platform setup) / (platform channel fees - website channel fees), normal month")

header_row = 10
for i, v in enumerate(["Logistics arrangement", "Setup incl. required upgrades (CNY)", "Monthly cost, normal (CNY)", "Capacity, normal config (orders/working day)", "Meets 90/day?", "Monthly cost, peak (CNY)", "Capacity, peak config (orders/working day)", "Meets 135/day?", "Formula"], 1):
    c = opt.cell(row=header_row, column=i, value=v); c.font = BOLD; c.fill = HDR_FILL; c.border = BOX; c.alignment = WRAP
opt.column_dimensions["H"].width = 14
opt.column_dimensions["I"].width = 62
# in-house: normal needs packing upgrade, peak needs packing + picking upgrades (see Capacity sheet)
lrows = [
    ("In-house (normal: packing upgrade; peak: + picking upgrade)",
     f"={R['ih_setup']}+{R['pack_up_s']}",
     f"={R['ih_fixed']}+{R['pack_up_m']}+{R['ih_per']}*{R['orders_n']}",
     "=Capacity!$B$13",
     f"={R['ih_fixed']}+{R['pack_up_m']}+{R['pick_up_m']}+{R['ih_per']}*{R['orders_p']}",
     "=Capacity!$B$20",
     "fixed fee + upgrade monthly fees + per-order fee x orders; setup in col B excludes the peak picking upgrade (CNY 1,500)"),
    ("Economy 3PL",
     f"={R['ec_setup']}",
     f"={R['ec_fixed']}+{R['ec_per']}*{R['orders_n']}",
     f"={R['ec_cap']}",
     f"={R['ec_fixed']}+{R['ec_per']}*{R['orders_p']}",
     f"={R['ec_cap']}",
     "fixed fee + per-order fee x orders; capacity is the provider's overall limit"),
    ("Express 3PL",
     f"={R['ex_setup']}",
     f"={R['ex_fixed']}+{R['ex_per']}*{R['orders_n']}",
     f"={R['ex_cap']}",
     f"={R['ex_fixed']}+{R['ex_per']}*{R['orders_p']}",
     f"={R['ex_cap']}",
     "fixed fee + per-order fee x orders; capacity is the provider's overall limit"),
]
for i, lr in enumerate(lrows):
    rr = header_row + 1 + i
    vals = [lr[0], lr[1], lr[2], lr[3], f'=IF(D{rr}>={R["orders_n"]}/{R["wdays"]},"Yes","No")', lr[4], lr[5], f'=IF(G{rr}>={R["orders_p"]}/{R["wdays"]},"Yes","No")', lr[6]]
    for col, v in enumerate(vals, 1):
        c = opt.cell(row=rr, column=col, value=v); c.border = BOX
        if col in (2, 3, 4, 6, 7):
            c.number_format = INT
        if col in (1, 9):
            c.alignment = WRAP
    O["log" + str(i)] = rr
opt.cell(row=15, column=1, value="Note: Economy 3PL fails the peak check (110 < 135). In-house setup for the peak configuration = col B + picking upgrade setup.").font = Font(italic=True)
opt.cell(row=16, column=1, value="In-house setup for the peak configuration (packing + picking upgrades)").font = BOLD
c = opt.cell(row=16, column=2, value=f"=B{header_row + 1}+{R['pick_up_s']}"); c.number_format = INT; c.border = BOX
opt.cell(row=16, column=9, value="col B in-house setup + picking upgrade setup (3,000 + 2,000 + 1,500)")

# ---------------------------------------------------------------- Capacity
cap = wb.create_sheet("Capacity")
title(cap, "Capacity check (Group 2): chosen in-house warehouse, normal and peak", "Every order passes picking, packing and dispatch; stations work in parallel; the slowest stage limits daily output (Appendix 2).")
header(cap, 4, ["Item", "Value", "Unit", "Formula / note"], [62, 14, 24, 64])
put(cap, 5, "Daily demand, normal month", f"={R['orders_n']}/{R['wdays']}", "orders per working day", "1,800 / 20", result=True)
put(cap, 6, "Daily demand, peak month", f"={R['orders_p']}/{R['wdays']}", "orders per working day", "2,700 / 20", result=True)
cap.cell(row=7, column=1, value="Normal month, initial stations (no upgrade)").font = BOLD
put(cap, 8, "Picking / packing / dispatch capacity", f'={R["pick0"]}&" / "&{R["pack0"]}&" / "&{R["disp0"]}', "orders per working day", "Appendix 2 initial stages", fmt="@")
put(cap, 9, "Line capacity (slowest stage)", f"=MIN({R['pick0']},{R['pack0']},{R['disp0']})", "orders per working day", "MIN(picking, packing, dispatch)")
put(cap, 10, "Shortfall against normal demand", "=MAX(0,B5-B9)", "orders per working day", "demand - capacity (packing is the bottleneck)")
put(cap, 11, "Orders that could not be processed in the month", "=B10*" + R['wdays'], "orders per month", "shortfall x 20 working days")
cap.cell(row=12, column=1, value="Normal month, with packing upgrade (chosen normal configuration)").font = BOLD
put(cap, 13, "Line capacity: MIN(picking 120, packing 140, dispatch 150)", f"=MIN({R['pick0']},{R['pack_up']},{R['disp0']})", "orders per working day", "upgrade raises packing only; picking becomes the bottleneck", result=True)
put(cap, 14, "Bottleneck stage", f'=IF(B13={R["pick0"]},"Picking",IF(B13={R["pack_up"]},"Packing","Dispatch"))', "", "", fmt="@")
put(cap, 15, "Spare capacity", "=B13-B5", "orders per working day", "capacity - demand")
put(cap, 16, "Utilisation of bottleneck", "=B5/B13", "%", "demand / capacity", fmt=PCT)
put(cap, 17, "Check", '=IF(B13>=B5,"PASS","FAIL")', "", "", fmt="@", result=True)
cap.cell(row=18, column=1, value="Peak month, packing upgrade only").font = BOLD
put(cap, 19, "Line capacity (packing upgrade only)", "=B13", "orders per working day", "picking 120 still limits")
cap.cell(row=19, column=4, value="picking 120 < 135: FAIL, shortfall shown below")
# row 20 = peak configuration capacity
put(cap, 20, "Peak line capacity with packing + picking upgrades: MIN(180, 140, 150)", f"=MIN({R['pick_up']},{R['pack_up']},{R['disp0']})", "orders per working day", "picking upgrade raises picking only; packing becomes the bottleneck", result=True)
put(cap, 21, "Shortfall at peak without picking upgrade", "=MAX(0,B6-B19)", "orders per working day", "135 - 120")
put(cap, 22, "Peak orders that could not be processed without picking upgrade", "=B21*" + R['wdays'], "orders per month", "shortfall x 20")
put(cap, 23, "Bottleneck stage after both upgrades", f'=IF(B20={R["pack_up"]},"Packing",IF(B20={R["disp0"]},"Dispatch","Picking"))', "", "", fmt="@")
put(cap, 24, "Spare capacity at peak after both upgrades", "=B20-B6", "orders per working day", "capacity - demand")
put(cap, 25, "Utilisation of bottleneck at peak", "=B6/B20", "%", "demand / capacity", fmt=PCT)
put(cap, 26, "Spare dispatch capacity at peak", f"={R['disp0']}-B6", "orders per working day", "dispatch 150 - 135")
put(cap, 27, "Peak check", '=IF(B20>=B6,"PASS","FAIL")', "", "", fmt="@", result=True)
cap.cell(row=29, column=1, value="3PL overall-limit checks (for comparison; station figures are not applied to 3PL)").font = BOLD
put(cap, 30, "Economy 3PL normal (110 vs 90)", f'=IF({R["ec_cap"]}>=B5,"PASS","FAIL")', "", "", fmt="@")
put(cap, 31, "Economy 3PL peak (110 vs 135)", f'=IF({R["ec_cap"]}>=B6,"PASS","FAIL")', "", "", fmt="@")
put(cap, 32, "Economy 3PL peak shortfall", f"=MAX(0,B6-{R['ec_cap']})", "orders per working day", "135 - 110")
put(cap, 33, "Express 3PL normal (160 vs 90)", f'=IF({R["ex_cap"]}>=B5,"PASS","FAIL")', "", "", fmt="@")
put(cap, 34, "Express 3PL peak (160 vs 135)", f'=IF({R["ex_cap"]}>=B6,"PASS","FAIL")', "", "", fmt="@")
put(cap, 35, "Express 3PL spare at peak", f"={R['ex_cap']}-B6", "orders per working day", "160 - 135")

# ---------------------------------------------------------------- Monthly surplus
ms = wb.create_sheet("Monthly_Surplus")
title(ms, "Monthly costs and operating surplus under the case assumptions (Groups 1 and 4)",
      "Surplus = revenue - product cost - channel fees - payment fees - logistics - tool monthly fees - other fixed costs. One-time investment excluded. Not net profit.")
header(ms, 4, ["Line (CNY per month unless stated)", "Plan A normal", "Plan A peak (chosen plan)", "Plan B normal", "Formula"], [48, 16, 18, 16, 66])
ms.cell(row=5, column=1, value="Configuration").font = BOLD
ms["B5"] = "Platform store, Service A, in-house + packing upgrade"
ms["C5"] = "As Plan A + picking upgrade"
ms["D5"] = "Independent website, Service B, Express 3PL"
for col in "BCD":
    ms[f"{col}5"].alignment = WRAP
ms.row_dimensions[5].height = 45

lines = [
    # row, label, A normal, A peak, B normal, formula text, fmt
    (6, "Orders", f"={R['orders_n']}", f"={R['orders_p']}", f"={R['orders_n']}", "Appendix 1", INT),
    (7, "Sales revenue", f"=B6*{R['price']}", f"=C6*{R['price']}", f"=D6*{R['price']}", "orders x CNY 120", INT),
    (8, "Product purchase costs", f"=B6*{R['cost']}", f"=C6*{R['cost']}", f"=D6*{R['cost']}", "orders x CNY 55", INT),
    (9, "Channel monthly fixed fee", f"={R['pl_fixed']}", f"={R['pl_fixed']}", f"={R['web_fixed']}", "Appendix 1 s.2", INT),
    (10, "Channel commission", f"={R['pl_comm']}*B7*{R['pl_share']}", f"={R['pl_comm']}*C7*{R['pl_share']}", f"={R['web_comm']}*D7*{R['web_share']}", "commission rate x revenue x platform share", INT),
    (11, "Channel fees (total)", "=B9+B10", "=C9+C10", "=D9+D10", "fixed fee + commission", INT),
    (12, "Payment fee per successful capture (CNY per order)", f"={P['fee'][0]}", f"={P['fee'][0]}", f"={P['fee'][1]}", "from Payment sheet", DEC2),
    (13, "Payment processing fees", "=B6*B12", "=C6*C12", "=D6*D12", "orders x fee per capture", INT),
    (14, "Logistics monthly fixed fee", f"={R['ih_fixed']}", f"={R['ih_fixed']}", f"={R['ex_fixed']}", "Appendix 2 s.1", INT),
    (15, "Upgrade monthly fees", f"={R['pack_up_m']}", f"={R['pack_up_m']}+{R['pick_up_m']}", "=0", "packing 1,200 (+ picking 800 at peak)", INT),
    (16, "Logistics per-order fees", f"=B6*{R['ih_per']}", f"=C6*{R['ih_per']}", f"=D6*{R['ex_per']}", "orders x per-order fee", INT),
    (17, "Logistics costs (total)", "=B14+B15+B16", "=C14+C15+C16", "=D14+D15+D16", "fixed + upgrades + per-order", INT),
    (18, "Tool: data integration monthly fee", f"={R['int_m']}", f"={R['int_m']}", f"={R['int_m']}", "both plans use it", INT),
    (19, "Tool: account, logging and backup package monthly fee", f"={R['sec_m']}", f"={R['sec_m']}", f"={R['sec_m']}", "both plans use it", INT),
    (20, "Tool: staff training monthly fee", f"={R['trn_m']}", f"={R['trn_m']}", f"={R['trn_m']}", "CNY 0", INT),
    (21, "Tool: barcode scanning monthly fee (not selected)", "=0", "=0", "=0", "not selected in either plan", INT),
    (22, "Monthly fees for selected tools (total)", "=SUM(B18:B21)", "=SUM(C18:C21)", "=SUM(D18:D21)", "sum of tool fees", INT),
    (23, "Other fixed operating costs", f"={R['other_fixed']}", f"={R['other_fixed']}", f"={R['other_fixed']}", "Appendix 1 s.1", INT),
    (24, "Total monthly costs", "=B8+B11+B13+B17+B22+B23", "=C8+C11+C13+C17+C22+C23", "=D8+D11+D13+D17+D22+D23", "product + channel + payment + logistics + tools + other fixed", INT),
    (25, "Costs excluding product purchases", "=B24-B8", "=C24-C8", "=D24-D8", "total costs - product costs", INT),
    (26, "Operating surplus under the case assumptions", "=B7-B24", "=C7-C24", "=D7-D24", "revenue - total monthly costs", INT),
    (27, "Operating surplus per order", "=B26/B6", "=C26/C6", "=D26/D6", "surplus / orders", DEC2),
]
for (rr, label, a, b, c, ftxt, fmt) in lines:
    ms.cell(row=rr, column=1, value=label).alignment = WRAP
    for col, v in zip((2, 3, 4), (a, b, c)):
        cell = ms.cell(row=rr, column=col, value=v)
        cell.number_format = fmt
        if rr in (24, 26):
            cell.fill = RESULT_FILL
            cell.font = BOLD
    ms.cell(row=rr, column=5, value=ftxt).alignment = WRAP
    for col in range(1, 6):
        ms.cell(row=rr, column=col).border = BOX
ms.cell(row=29, column=1, value="Peak-month changes vs normal month for the chosen plan (Plan A)").font = BOLD
header(ms, 30, ["Line", "Normal", "Peak", "Change", "Reason"])
chg = [
    (7, "Sales revenue", "variable: +900 orders x CNY 120"),
    (8, "Product purchase costs", "variable: +900 orders x CNY 55"),
    (9, "Channel monthly fixed fee", "fixed: no change (same channel)"),
    (10, "Channel commission", "variable: 3% of higher platform sales value"),
    (13, "Payment processing fees", "variable: +900 captures x CNY 1.70"),
    (14, "Logistics monthly fixed fee", "fixed: no change (same arrangement)"),
    (15, "Upgrade monthly fees", "fixed fee changes only because the picking upgrade is added (+CNY 800)"),
    (16, "Logistics per-order fees", "variable: +900 orders x CNY 6"),
    (22, "Monthly fees for selected tools", "fixed: no change"),
    (23, "Other fixed operating costs", "fixed: no change"),
    (24, "Total monthly costs", "sum of changes"),
    (26, "Operating surplus under the case assumptions", "revenue change - cost change"),
]
for i, (src, label, reason) in enumerate(chg):
    rr = 31 + i
    ms.cell(row=rr, column=1, value=label)
    ms.cell(row=rr, column=2, value=f"=B{src}").number_format = INT
    ms.cell(row=rr, column=3, value=f"=C{src}").number_format = INT
    ms.cell(row=rr, column=4, value=f"=C{rr}-B{rr}").number_format = INT
    ms.cell(row=rr, column=5, value=reason).alignment = WRAP
    for col in range(1, 6):
        ms.cell(row=rr, column=col).border = BOX
ms.cell(row=44, column=1, value="Plan B peak month is not calculated: not required for the non-chosen plan (lecturer's clarification).").font = Font(italic=True)

# ---------------------------------------------------------------- Setup budget
sb = wb.create_sheet("Setup_Budget")
title(sb, "One-time setup investment against the CNY 18,000 budget (Group 1)", "Covers only channel setup, payment activation, logistics setup, upgrades and tool setup. Stock purchases and monthly costs are funded separately.")
header(sb, 4, ["Item", "Plan A (chosen)", "Plan B", "Source", "Timing"], [52, 16, 16, 30, 40])
sitems = [
    (5, "Channel setup", f"={R['pl_setup']}", f"={R['web_setup']}", "Appendix 1 s.2", "Month 1, before launch"),
    (6, "Payment activation", f"={R['pa_act']}", f"={R['pb_act']}", "Appendix 1 s.3", "Month 1, before launch"),
    (7, "Logistics setup", f"={R['ih_setup']}", f"={R['ex_setup']}", "Appendix 2 s.1", "Month 1, before launch"),
    (8, "Packing upgrade (in-house only)", f"={R['pack_up_s']}", "=0", "Appendix 2 s.1", "Month 1, before launch"),
    (9, "Order-inventory data integration", f"={R['int_s']}", f"={R['int_s']}", "Appendix 2 s.3", "Month 1, before launch"),
    (10, "Account, logging and backup package", f"={R['sec_s']}", f"={R['sec_s']}", "Appendix 2 s.3", "Month 1, before launch"),
    (11, "Staff training and process drill", f"={R['trn_s']}", f"={R['trn_s']}", "Appendix 2 s.3", "Month 1, before launch"),
    (12, "Barcode scanning (not selected)", "=0", "=0", "Appendix 2 s.3", "-"),
]
for (rr, label, a, b, src, timing) in sitems:
    vals = [label, a, b, src, timing]
    for col, v in enumerate(vals, 1):
        c = sb.cell(row=rr, column=col, value=v); c.border = BOX
        if col in (2, 3):
            c.number_format = INT
put_rows = [
    (13, "Setup investment for the normal-month plan", "=SUM(B5:B12)", "=SUM(C5:C12)"),
    (14, "Peak change: picking upgrade (Plan A only)", f"={R['pick_up_s']}", "=0"),
    (15, "Cumulative setup investment incl. peak changes", "=B13+B14", "=C13+C14"),
    (16, "Setup budget", f"={R['budget']}", f"={R['budget']}"),
    (17, "Remaining headroom", "=B16-B15", "=C16-C15"),
]
for (rr, label, a, b) in put_rows:
    sb.cell(row=rr, column=1, value=label).font = BOLD
    for col, v in ((2, a), (3, b)):
        c = sb.cell(row=rr, column=col, value=v); c.number_format = INT; c.border = BOX
        if rr in (13, 15, 17):
            c.fill = RESULT_FILL; c.font = BOLD
    sb.cell(row=rr, column=1).border = BOX
sb.cell(row=14, column=5, value="Installed in the last working days of month 2 (before the peak)")
sb.cell(row=18, column=1, value="Within budget?").font = BOLD
sb["B18"] = '=IF(B15<=B16,"YES","NO")'
sb["C18"] = '=IF(C15<=C16,"YES","NO")'
sb.cell(row=20, column=1, value="Rejected peak alternative: switch Plan A to Express 3PL in month 3").font = BOLD
put(sb, 21, "Cumulative setup if switched (in-house fees not refunded)", f"=B13+{R['ex_setup']}", "CNY", "normal-plan setup + Express 3PL setup")
put(sb, 22, "Express 3PL peak logistics cost", f"={R['ex_fixed']}+{R['ex_per']}*{R['orders_p']}", "CNY per month", "1,000 + 11 x 2,700")
put(sb, 23, "In-house + both upgrades peak logistics cost", "=Monthly_Surplus!$C$17", "CNY per month", "from Monthly_Surplus")
put(sb, 24, "Extra peak-month cost of switching", "=B22-B23", "CNY per month", "Express - in-house")
put(sb, 25, "Cumulative setup if picking upgrade is bought and Plan A then switches", f"=B15+{R['ex_setup']}", "CNY", "exceeds 18,000: switch decision must come before the upgrade")
put(sb, 26, "Plan A cumulative setup if barcode scanning were also bought (rejected)", f"=B15+{R['bar_s']}", "CNY", "exceeds 18,000")

# ---------------------------------------------------------------- Three-month totals
tm = wb.create_sheet("Three_Month")
title(tm, "Three-month totals (Case 1 both plans; Case 2 chosen plan only)", "One-time investment is listed separately. 'After deducting setup' is shown only as a clearly labelled extra line.")
header(tm, 4, ["Case 1: three normal months", "Plan A", "Plan B", "Formula"], [56, 16, 16, 56])
t1 = [
    (5, "Month 1 operating surplus", "=Monthly_Surplus!$B$26", "=Monthly_Surplus!$D$26", "normal-month surplus"),
    (6, "Month 2 operating surplus", "=Monthly_Surplus!$B$26", "=Monthly_Surplus!$D$26", "normal-month surplus"),
    (7, "Month 3 operating surplus", "=Monthly_Surplus!$B$26", "=Monthly_Surplus!$D$26", "normal-month surplus"),
    (8, "Three-month operating surplus under the case assumptions", "=SUM(B5:B7)", "=SUM(C5:C7)", "sum of months"),
    (9, "One-time setup investment (listed separately)", "=Setup_Budget!$B$13", "=Setup_Budget!$C$13", "Setup_Budget sheet"),
    (10, "For information only: three-month surplus after deducting setup investment", "=B8-B9", "=C8-C9", "surplus - setup (labelled, not the surplus measure)"),
]
for (rr, label, a, b, f) in t1:
    for col, v in enumerate([label, a, b, f], 1):
        c = tm.cell(row=rr, column=col, value=v); c.border = BOX
        if col in (2, 3):
            c.number_format = INT
            if rr in (8, 9):
                c.fill = RESULT_FILL; c.font = BOLD
        if col == 1:
            c.alignment = WRAP
header(tm, 12, ["Case 2: two normal months + one peak month (Plan A, chosen)", "Plan A", "", "Formula"])
t2 = [
    (13, "Month 1 operating surplus (normal)", "=Monthly_Surplus!$B$26", "normal"),
    (14, "Month 2 operating surplus (normal)", "=Monthly_Surplus!$B$26", "normal; picking upgrade installed at end of month 2, monthly fee from month 3 (assumption)"),
    (15, "Month 3 operating surplus (peak, with picking upgrade)", "=Monthly_Surplus!$C$26", "peak"),
    (16, "Three-month operating surplus under the case assumptions", "=SUM(B13:B15)", "sum of months"),
    (17, "One-time setup investment, normal plan", "=Setup_Budget!$B$13", "Setup_Budget"),
    (18, "Additional one-time cost for the peak: picking upgrade", "=Setup_Budget!$B$14", "Setup_Budget"),
    (19, "Additional monthly cost for the peak: picking upgrade fee", f"={R['pick_up_m']}", "included in month 3 logistics"),
    (20, "Cumulative one-time setup investment (listed separately)", "=B17+B18", "must be <= 18,000"),
    (21, "For information only: three-month surplus after deducting setup investment", "=B16-B20", "surplus - setup (labelled)"),
    (22, "Case 2 minus Case 1 (Plan A three-month surplus)", "=B16-B8", "effect of the peak month"),
]
for (rr, label, a, f) in t2:
    for col, v in enumerate([label, a, "", f], 1):
        c = tm.cell(row=rr, column=col, value=v); c.border = BOX
        if col == 2:
            c.number_format = INT
            if rr in (16, 20):
                c.fill = RESULT_FILL; c.font = BOLD
        if col in (1, 4):
            c.alignment = WRAP

# ---------------------------------------------------------------- Stock
st = wb.create_sheet("Stock")
title(st, "Stock available, demand before replenishment, shortage and replenishment (Group 3)", "Order placed before work on day d is usable before work on day d+3 (3 full working days). The stock timing check is separate from the full-month model.")
header(st, 4, ["Item", "Value", "Unit", "Formula / note"], [60, 14, 26, 66])
put(st, 5, "Physical stock on hand", f"={R['phys']}", "items", "Appendix 2 s.2")
put(st, 6, "Less: reserved for earlier orders", f"={R['reserved']}", "items", "not available for new orders")
put(st, 7, "Less: damaged and on hold", f"={R['hold']}", "items", "not saleable until inspected and released")
put(st, 8, "Plus: incoming stock available immediately", f"={R['incoming']}", "items", "Appendix 2 s.2")
put(st, 9, "Stock available for new orders", "=B5-B6-B7+B8", "items", "450 - 90 - 10 + 0", result=True)
put(st, 10, "Normal daily demand", f"={R['orders_n']}/{R['wdays']}", "items per working day", "one item per order")
put(st, 11, "Normal demand before replenishment arrives (lead-time demand)", f"=B10*{R['lead']}", "items", "90 x 3 working days", result=True)
put(st, 12, "Normal: surplus (+) / shortage (-) over the lead time", "=B9-B11", "items", "available - lead-time demand", result=True)
put(st, 13, "Peak daily demand", f"={R['orders_p']}/{R['wdays']}", "items per working day", "one item per order")
put(st, 14, "Peak demand before replenishment arrives (lead-time demand)", f"=B13*{R['lead']}", "items", "135 x 3 working days", result=True)
put(st, 15, "Peak: surplus (+) / shortage (-) over the lead time (same snapshot)", "=B9-B14", "items", "available - lead-time demand", result=True)
put(st, 16, "Peak: day on which stock runs out without advance stock", "=ROUNDUP(B9/B13,0)", "working day", "350 / 135 = 2.6, so day 3 cannot be fully met")
put(st, 17, "Normal: stock-covered working days", "=B9/B10", "working days", "350 / 90", fmt=DEC2)
put(st, 18, "Peak: stock-covered working days", "=B9/B13", "working days", "350 / 135", fmt=DEC2)
st.cell(row=19, column=1, value="Replenishment policy (own assumption, labelled on Inputs)").font = BOLD
put(st, 20, "Normal reorder point = demand over lead time + safety stock", f"=B10*({R['lead']}+{R['safety']})", "items (stock position)", "90 x (3 + 1)")
put(st, 21, "Normal order quantity = 5 working days of demand", f"=B10*{R['cycle']}", "items per order", "90 x 5", result=True)
put(st, 22, "Funding per normal replenishment order", f"=B21*{R['cost']}", "CNY", "450 x CNY 55 (outside the setup budget)", result=True)
put(st, 23, "Peak reorder point", f"=B13*({R['lead']}+{R['safety']})", "items (stock position)", "135 x (3 + 1)")
put(st, 24, "Peak order quantity = 5 working days of peak demand", f"=B13*{R['cycle']}", "items per order", "135 x 5", result=True)
put(st, 25, "Funding for the advance peak order", f"=B24*{R['cost']}", "CNY", "675 x CNY 55 (outside the setup budget)", result=True)
put(st, 26, "Minimum advance quantity just to close the gap", "=MAX(0,-B15)", "items", "shortage over the peak lead time")
put(st, 27, "Funding for the minimum advance quantity", f"=B26*{R['cost']}", "CNY", "55 x CNY 55")
put(st, 28, "Latest order time for advance stock to be usable on peak day 1", f'="Before work on the "&{R["lead"]}&"rd-last working day before the event (month 2, day "&({R["wdays"]}-{R["lead"]}+1)&")"', "", "3 full working days: month 2 days 18, 19, 20", fmt="@")
put(st, 29, "Latest order time for the 55-item gap only (usable on peak day 3)", '="Before work on the last working day before the event (month 2, day 20)"', "", "3 full working days: month 2 day 20, peak days 1 and 2", fmt="@")
put(st, 30, "Starting stock on peak day 1 with advance order", "=B9+B24", "items", "350 + 675")

# Day-by-day simulations
def simulate(ws, top, label, daily_ref, rop_ref, q_ref, pre_arrival):
    ws.cell(row=top, column=6, value=label).font = BOLD
    cols = ["Working day", "Received before work", "Opening stock", "On order (placed in last 2 days)", "Order placed before work", "Demand", "Shipped", "Unmet demand (wait for stock)", "Closing stock"]
    for i, h in enumerate(cols):
        c = ws.cell(row=top + 1, column=6 + i, value=h); c.font = BOLD; c.fill = HDR_FILL; c.border = BOX; c.alignment = WRAP
    first = top + 2
    for d in range(1, 21):
        rr = first + d - 1
        F, G, H, I, J, K, L, M, N = [f"{get_column_letter(6 + i)}{rr}" for i in range(9)]
        ws[F] = d
        # received = order placed 3 rows earlier (lead time); day 1 may receive the advance order
        if d == 1:
            ws[G] = pre_arrival
        elif d <= 3:
            ws[G] = 0
        else:
            ws[G] = f"=J{rr - 3}"
        ws[H] = f"=Stock!$B$9+{G}" if d == 1 else f"=N{rr - 1}+{G}"
        if d == 1:
            ws[I] = 0
        elif d == 2:
            ws[I] = f"=J{rr - 1}"
        else:
            ws[I] = f"=J{rr - 1}+J{rr - 2}"
        ws[J] = f"=IF({H}+{I}<={rop_ref},{q_ref},0)"
        ws[K] = f"={daily_ref}"
        ws[L] = f"=MIN({K},{H})"
        ws[M] = f"={K}-{L}"
        ws[N] = f"={H}-{L}"
        for col in range(6, 15):
            ws.cell(row=rr, column=col).border = BOX
            ws.cell(row=rr, column=col).number_format = INT
    last = first + 19
    tr = last + 1
    ws.cell(row=tr, column=6, value="Totals / min").font = BOLD
    ws[f"G{tr}"] = f"=SUM(G{first}:G{last})"
    ws[f"J{tr}"] = f"=SUM(J{first}:J{last})"
    ws[f"L{tr}"] = f"=SUM(L{first}:L{last})"
    ws[f"M{tr}"] = f"=SUM(M{first}:M{last})"
    ws[f"N{tr}"] = f"=MIN(N{first}:N{last})"
    for col in "GJLMN":
        ws[f"{col}{tr}"].font = BOLD
        ws[f"{col}{tr}"].fill = RESULT_FILL
    return tr

for i, w in enumerate([10, 12, 12, 14, 14, 10, 10, 14, 12]):
    st.column_dimensions[get_column_letter(6 + i)].width = w
st.column_dimensions["E"].width = 3
tr_n = simulate(st, 4, "Sim 1: normal month (ROP 360, Q 450)", "$B$10", "$B$20", "$B$21", 0)
tr_p0 = simulate(st, 28, "Sim 2: peak month, same snapshot, NO advance order (ROP 540, Q 675)", "$B$13", "$B$23", "$B$24", 0)
tr_p1 = simulate(st, 52, "Sim 3: peak month WITH advance order of 675 usable before peak day 1", "$B$13", "$B$23", "$B$24", "=$B$24")
put(st, 32, "Sim 1: total unmet demand in normal month", f"=M{tr_n}", "items", "should be 0")
put(st, 33, "Sim 1: lowest closing stock in normal month", f"=N{tr_n}", "items", "buffer never used up")
put(st, 34, "Sim 2: total unmet demand at peak without advance order", f"=M{tr_p0}", "items", "equals the 55-item gap on day 3", result=True)
put(st, 35, "Sim 3: total unmet demand at peak with advance order", f"=M{tr_p1}", "items", "should be 0", result=True)
put(st, 36, "Sim 3: lowest closing stock at peak with advance order", f"=N{tr_p1}", "items", "")
put(st, 37, "Sim 1: replenishment items ordered in normal month", f"=J{tr_n}", "items", "4 orders x 450")
put(st, 38, "Sim 3: replenishment items ordered in peak month (excl. advance)", f"=J{tr_p1}", "items", "orders placed during the peak month")
put(st, 40, "Captured cash waiting for payout, Service A, normal", f"={P['floatn'][0]}", "CNY", "3 days x CNY 10,800 (Payment sheet)")
put(st, 41, "Captured cash waiting for payout, Service A, peak", f"={P['floatp'][0]}", "CNY", "3 days x CNY 16,200 (Payment sheet)")
st.cell(row=43, column=1, value="If the Sim 2 unmet orders wait instead (all orders are eventually completed): backlog against peak line capacity").font = BOLD
put(st, 44, "Orders to process on peak day 4 (waiting orders + day-4 demand)", "=B34+B13", "orders", "55 + 135")
put(st, 45, "Peak line capacity with both upgrades", "=Capacity!$B$20", "orders per working day", "packing is the bottleneck")
put(st, 46, "Orders still waiting after day 4", "=MAX(0,B44-B45)", "orders", "190 - 140")
put(st, 47, "Spare capacity per peak day for clearing the backlog", "=B45-B13", "orders per working day", "140 - 135")
put(st, 48, "Working days to clear the backlog (from day 4)", "=ROUNDUP(B34/B47,0)", "working days", "55 / 5", result=True)
put(st, 49, "Peak working day on which the backlog is cleared", "=Inputs!$C$63+B48", "working day", "day 3 + 11")

# ---------------------------------------------------------------- Plan comparison
pc = wb.create_sheet("Plan_Comparison")
title(pc, "Comparison of the two candidate plans on the same basis (Task 6)")
header(pc, 4, ["Measure", "Plan A", "Plan B", "Unit"], [52, 40, 40, 26])
pcr = [
    ("Channel", "Platform store", "Independent website", ""),
    ("Payment service", "Service A", "Service B", ""),
    ("Logistics", "In-house warehouse + packing upgrade", "Express 3PL", ""),
    ("Tools", "Integration, security package, training", "Integration, security package, training", ""),
    ("Setup investment (normal plan)", "=Setup_Budget!$B$13", "=Setup_Budget!$C$13", "CNY"),
    ("Setup headroom (normal plan)", f"={R['budget']}-B9", f"={R['budget']}-C9", "CNY"),
    ("Normal-month total costs", "=Monthly_Surplus!$B$24", "=Monthly_Surplus!$D$24", "CNY per month"),
    ("Normal-month costs excluding product purchases", "=Monthly_Surplus!$B$25", "=Monthly_Surplus!$D$25", "CNY per month"),
    ("Normal-month operating surplus (case assumptions)", "=Monthly_Surplus!$B$26", "=Monthly_Surplus!$D$26", "CNY per month"),
    ("Three normal months operating surplus", "=Three_Month!$B$8", "=Three_Month!$C$8", "CNY"),
    ("Normal-month daily capacity", "=Capacity!$B$13", f"={R['ex_cap']}", "orders per working day"),
    ("Spare capacity vs 90 orders/day", "=B15-Capacity!$B$5", "=C15-Capacity!$B$5", "orders per working day"),
    ("Peak capacity without further investment", "=Capacity!$B$19", f"={R['ex_cap']}", "orders per working day"),
    ("Quoted delivery time", "1-3 working days after dispatch (plus internal queue)", "1-2 working days after order acceptance", "quoted, not proven"),
    ("Payout delay", "3 working days", "1 working day", ""),
    ("Normal-month surplus difference (A - B)", "=B13-C13", "", "CNY per month"),
]
for i, (m, a, b, u) in enumerate(pcr):
    rr = 5 + i
    for col, v in enumerate([m, a, b, u], 1):
        c = pc.cell(row=rr, column=col, value=v); c.border = BOX; c.alignment = WRAP
        if col in (2, 3):
            c.number_format = INT

# cost structure: fixed per month and variable per order, excluding product purchases (CNY 55 per order in both plans)
pc.cell(row=22, column=1, value="Cost structure excluding product purchases (product cost is CNY 55 per order in both plans)").font = BOLD
DEC2F = "#,##0.00"
cs = [
    (23, "Fixed costs per month, normal configuration", "=Monthly_Surplus!$B$9+Monthly_Surplus!$B$14+Monthly_Surplus!$B$15+Monthly_Surplus!$B$22+Monthly_Surplus!$B$23",
     "=Monthly_Surplus!$D$9+Monthly_Surplus!$D$14+Monthly_Surplus!$D$15+Monthly_Surplus!$D$22+Monthly_Surplus!$D$23", "CNY per month", INT),
    (24, "Variable cost per order (commission + payment fee + logistics per order)", "=(Monthly_Surplus!$B$10+Monthly_Surplus!$B$13+Monthly_Surplus!$B$16)/Monthly_Surplus!$B$6",
     "=(Monthly_Surplus!$D$10+Monthly_Surplus!$D$13+Monthly_Surplus!$D$16)/Monthly_Surplus!$D$6", "CNY per order", DEC2F),
    (25, "Check: fixed + variable x 1,800 orders = normal costs excluding product", f"=B23+B24*{R['orders_n']}", f"=C23+C24*{R['orders_n']}", "CNY per month", INT),
    (26, "Fixed costs per month, peak configuration (Plan A adds the picking upgrade fee)", "=Monthly_Surplus!$C$9+Monthly_Surplus!$C$14+Monthly_Surplus!$C$15+Monthly_Surplus!$C$22+Monthly_Surplus!$C$23", "=C23", "CNY per month", INT),
    (27, "Plan A higher fixed cost in peak configuration (A - B)", "=B26-C26", "", "CNY per month", INT),
    (28, "Plan A lower variable cost per order (B - A)", "=C24-B24", "", "CNY per order", DEC2F),
    (29, "Orders per month above which Plan A (peak configuration) is cheaper", "=ROUNDUP(B27/B28,0)", "", "orders per month", INT),
    (30, "Monthly order capacity: normal configuration", f"=Capacity!$B$13*{R['wdays']}", f"={R['ex_cap']}*{R['wdays']}", "orders per month", INT),
    (31, "Monthly order capacity: with peak upgrade (Plan A)", f"=Capacity!$B$20*{R['wdays']}", f"={R['ex_cap']}*{R['wdays']}", "orders per month", INT),
]
for rr, m, a_, b_, u, f_ in cs:
    for col, v in enumerate([m, a_, b_, u], 1):
        c = pc.cell(row=rr, column=col, value=v); c.border = BOX; c.alignment = WRAP
        if col in (2, 3):
            c.number_format = f_

# ---------------------------------------------------------------- Funding
fu = wb.create_sheet("Funding")
title(fu, "Additional funding needed beyond the CNY 18,000 setup budget", "Stock purchases and money waiting for payout are funded separately (Appendix 1). The items arise at different times; the total is the amount to arrange before each date, not one payment.")
header(fu, 4, ["Item", "Plan A", "Plan B", "When it is needed", "Formula / note"], [52, 14, 14, 40, 52])
fr = [
    (5, "First stock order (normal order quantity)", "=Stock!$B$22", "=Stock!$B$22", "Before work on day 1 of month 1", "450 items x CNY 55"),
    (6, "Advance peak stock order", "=Stock!$B$25", "=Stock!$B$25", "Before work on day 18 of month 2", "675 items x CNY 55"),
    (7, "Captured cash waiting for payout at peak", "=Payment!$B$14", "=Payment!$C$14", "Throughout the peak month", "payout days x peak captured sales per day"),
    (8, "Total additional funding to arrange", "=SUM(B5:B7)", "=SUM(C5:C7)", "", "outside the setup budget"),
]
for rr, m, a_, b_, w, note in fr:
    for col, v in enumerate([m, a_, b_, w, note], 1):
        c = fu.cell(row=rr, column=col, value=v); c.border = BOX; c.alignment = WRAP
        if col in (2, 3):
            c.number_format = INT
    if rr == 8:
        for col in range(1, 6):
            fu.cell(row=rr, column=col).font = BOLD
put(fu, 9, "Share of Plan A total that is peak cash waiting for payout", "=B7/B8", "", "48,600 / 110,475", fmt="0%")
fu.cell(row=10, column=1, value="Later regular stock orders (CNY 24,750 each) are paid from sales payouts once these start, so they are not added again.").font = Font(italic=True)

# ---------------------------------------------------------------- Key results
kr = wb.create_sheet("Key_Results")
title(kr, "Key results cited in the report (final PDF cross-check)", "Every number here is a live link to the calculation sheets.")
header(kr, 4, ["#", "Result", "Value", "Unit", "Sheet"], [5, 70, 14, 24, 20])
keys = [
    ("Daily demand, normal", "=Capacity!$B$5", "orders per working day", "Capacity", INT),
    ("Daily demand, peak", "=Capacity!$B$6", "orders per working day", "Capacity", INT),
    ("Payment fee per order, Service A", f"={P['fee'][0]}", "CNY per order", "Payment", DEC2),
    ("Payment fee per order, Service B", f"={P['fee'][1]}", "CNY per order", "Payment", DEC2),
    ("Payment fees normal month, Service A", f"={P['mn'][0]}", "CNY per month", "Payment", INT),
    ("Payment fees normal month, Service B", f"={P['mn'][1]}", "CNY per month", "Payment", INT),
    ("Monthly fee saving of A over B, normal", "=Payment!$D$7", "CNY per month", "Payment", INT),
    ("Activation fee difference (A - B)", f"={P['act'][0]}-{P['act'][1]}", "CNY", "Payment", INT),
    ("Months to recover A's higher activation fee", f"={P['breakeven']}", "months", "Payment", DEC2),
    ("Cash waiting for payout, Service A, normal", f"={P['floatn'][0]}", "CNY", "Payment", INT),
    ("Cash waiting for payout, Service B, normal", f"={P['floatn'][1]}", "CNY", "Payment", INT),
    ("Cash waiting for payout, Service A, peak", f"={P['floatp'][0]}", "CNY", "Payment", INT),
    ("Channel fees normal: platform store", f"=Options!$D${O['pl']}", "CNY per month", "Options", INT),
    ("Channel fees normal: independent website", f"=Options!$D${O['web']}", "CNY per month", "Options", INT),
    ("Channel fees normal: combined channels", f"=Options!$D${O['cb']}", "CNY per month", "Options", INT),
    ("Channel fees peak: platform store", f"=Options!$F${O['pl']}", "CNY per month", "Options", INT),
    ("Website vs platform payback of extra setup", "=Options!$B$8", "months", "Options", DEC2),
    ("Three-month channel cost: platform store", f"=Options!$H${O['pl']}", "CNY", "Options", INT),
    ("Three-month channel cost: independent website", f"=Options!$H${O['web']}", "CNY", "Options", INT),
    ("Three-month channel cost: combined channels", f"=Options!$H${O['cb']}", "CNY", "Options", INT),
    ("Payment three normal months incl. activation, Service A", f"={P['tot3'][0]}", "CNY", "Payment", INT),
    ("Payment three normal months incl. activation, Service B", f"={P['tot3'][1]}", "CNY", "Payment", INT),
    ("Payment fees peak month, Service A", f"={P['mp'][0]}", "CNY per month", "Payment", INT),
    ("Cash waiting for payout, Service B, peak", f"={P['floatp'][1]}", "CNY", "Payment", INT),
    ("Logistics normal: in-house + packing upgrade", f"=Options!$C${O['log0']}", "CNY per month", "Options", INT),
    ("Logistics normal: Economy 3PL", f"=Options!$C${O['log1']}", "CNY per month", "Options", INT),
    ("Logistics normal: Express 3PL", f"=Options!$C${O['log2']}", "CNY per month", "Options", INT),
    ("Logistics peak: in-house + both upgrades", f"=Options!$F${O['log0']}", "CNY per month", "Options", INT),
    ("Logistics peak: Express 3PL", f"=Options!$F${O['log2']}", "CNY per month", "Options", INT),
    ("In-house initial line capacity (packing bottleneck)", "=Capacity!$B$9", "orders per working day", "Capacity", INT),
    ("In-house initial shortfall vs normal demand", "=Capacity!$B$10", "orders per working day", "Capacity", INT),
    ("In-house initial: orders not processed per normal month", "=Capacity!$B$11", "orders per month", "Capacity", INT),
    ("In-house capacity with packing upgrade (picking bottleneck)", "=Capacity!$B$13", "orders per working day", "Capacity", INT),
    ("Normal utilisation of bottleneck", "=Capacity!$B$16", "%", "Capacity", PCT),
    ("Peak shortfall without picking upgrade", "=Capacity!$B$21", "orders per working day", "Capacity", INT),
    ("In-house peak capacity with both upgrades (packing bottleneck)", "=Capacity!$B$20", "orders per working day", "Capacity", INT),
    ("Peak spare capacity after both upgrades", "=Capacity!$B$24", "orders per working day", "Capacity", INT),
    ("Peak utilisation of bottleneck", "=Capacity!$B$25", "%", "Capacity", PCT),
    ("Stock available for new orders", "=Stock!$B$9", "items", "Stock", INT),
    ("Normal 3-day demand", "=Stock!$B$11", "items", "Stock", INT),
    ("Normal surplus over lead time", "=Stock!$B$12", "items", "Stock", INT),
    ("Peak 3-day demand", "=Stock!$B$14", "items", "Stock", INT),
    ("Peak shortage over lead time", "=Stock!$B$15", "items", "Stock", INT),
    ("Normal order quantity", "=Stock!$B$21", "items", "Stock", INT),
    ("Normal reorder point", "=Stock!$B$20", "items", "Stock", INT),
    ("Funding per normal replenishment order", "=Stock!$B$22", "CNY", "Stock", INT),
    ("Peak advance order quantity", "=Stock!$B$24", "items", "Stock", INT),
    ("Peak reorder point", "=Stock!$B$23", "items", "Stock", INT),
    ("Funding for advance peak order", "=Stock!$B$25", "CNY", "Stock", INT),
    ("Funding for minimum 55-item gap", "=Stock!$B$27", "CNY", "Stock", INT),
    ("Lowest closing stock, peak with advance order", "=Stock!$B$36", "items", "Stock", INT),
    ("Peak orders not processed per month without picking upgrade", "=Capacity!$B$22", "orders per month", "Capacity", INT),
    ("Economy 3PL peak shortfall", "=Capacity!$B$32", "orders per working day", "Capacity", INT),
    ("Unmet peak demand without advance order (day 3)", "=Stock!$B$34", "items", "Stock", INT),
    ("Waiting orders to process on peak day 4", "=Stock!$B$44", "orders", "Stock", INT),
    ("Orders still waiting after peak day 4", "=Stock!$B$46", "orders", "Stock", INT),
    ("Working days to clear the waiting backlog", "=Stock!$B$48", "working days", "Stock", INT),
    ("Peak day on which the backlog is cleared", "=Stock!$B$49", "working day", "Stock", INT),
    ("In-house setup, peak configuration", "=Options!$B$16", "CNY", "Options", INT),
    ("Plan A fixed costs per month (normal, excl. product)", "=Plan_Comparison!$B$23", "CNY per month", "Plan_Comparison", INT),
    ("Plan B fixed costs per month (excl. product)", "=Plan_Comparison!$C$23", "CNY per month", "Plan_Comparison", INT),
    ("Plan A variable cost per order (excl. product)", "=Plan_Comparison!$B$24", "CNY per order", "Plan_Comparison", DEC2),
    ("Plan B variable cost per order (excl. product)", "=Plan_Comparison!$C$24", "CNY per order", "Plan_Comparison", DEC2),
    ("Plan A fixed costs per month, peak configuration", "=Plan_Comparison!$B$26", "CNY per month", "Plan_Comparison", INT),
    ("Orders above which Plan A peak configuration is cheaper", "=Plan_Comparison!$B$29", "orders per month", "Plan_Comparison", INT),
    ("Plan A monthly capacity, normal configuration", "=Plan_Comparison!$B$30", "orders per month", "Plan_Comparison", INT),
    ("Plan A monthly capacity, peak configuration", "=Plan_Comparison!$B$31", "orders per month", "Plan_Comparison", INT),
    ("Plan B monthly capacity", "=Plan_Comparison!$C$30", "orders per month", "Plan_Comparison", INT),
    ("Additional funding total, Plan A", "=Funding!$B$8", "CNY", "Funding", INT),
    ("Additional funding total, Plan B", "=Funding!$C$8", "CNY", "Funding", INT),
    ("Share of Plan A funding that is peak payout float", "=Funding!$B$9", "", "Funding", "0%"),
    ("Lowest closing stock, normal month", "=Stock!$B$33", "items", "Stock", INT),
    ("Replenishment ordered in normal month", "=Stock!$B$37", "items", "Stock", INT),
    ("Replenishment ordered during peak month (excl. advance)", "=Stock!$B$38", "items", "Stock", INT),
    ("Peak revenue change vs normal", "=Monthly_Surplus!$D$31", "CNY per month", "Monthly_Surplus", INT),
    ("Peak product cost change", "=Monthly_Surplus!$D$32", "CNY per month", "Monthly_Surplus", INT),
    ("Peak commission change", "=Monthly_Surplus!$D$34", "CNY per month", "Monthly_Surplus", INT),
    ("Peak payment fee change", "=Monthly_Surplus!$D$35", "CNY per month", "Monthly_Surplus", INT),
    ("Peak upgrade fee change", "=Monthly_Surplus!$D$37", "CNY per month", "Monthly_Surplus", INT),
    ("Peak per-order logistics change", "=Monthly_Surplus!$D$38", "CNY per month", "Monthly_Surplus", INT),
    ("Peak total cost change", "=Monthly_Surplus!$D$41", "CNY per month", "Monthly_Surplus", INT),
    ("Plan A normal costs excluding product", "=Monthly_Surplus!$B$25", "CNY per month", "Monthly_Surplus", INT),
    ("Plan B normal costs excluding product", "=Monthly_Surplus!$D$25", "CNY per month", "Monthly_Surplus", INT),
    ("Plan A peak revenue", "=Monthly_Surplus!$C$7", "CNY per month", "Monthly_Surplus", INT),
    ("Plan A peak product cost", "=Monthly_Surplus!$C$8", "CNY per month", "Monthly_Surplus", INT),
    ("Normal revenue", "=Monthly_Surplus!$B$7", "CNY per month", "Monthly_Surplus", INT),
    ("Normal product cost", "=Monthly_Surplus!$B$8", "CNY per month", "Monthly_Surplus", INT),
    ("Case 2 minus Case 1, Plan A", "=Three_Month!$B$22", "CNY", "Three_Month", INT),
    ("Upgrade then switch: cumulative setup", "=Setup_Budget!$B$25", "CNY", "Setup_Budget", INT),
    ("Plan A normal-month total costs", "=Monthly_Surplus!$B$24", "CNY per month", "Monthly_Surplus", INT),
    ("Plan A normal-month operating surplus", "=Monthly_Surplus!$B$26", "CNY per month", "Monthly_Surplus", INT),
    ("Plan B normal-month total costs", "=Monthly_Surplus!$D$24", "CNY per month", "Monthly_Surplus", INT),
    ("Plan B normal-month operating surplus", "=Monthly_Surplus!$D$26", "CNY per month", "Monthly_Surplus", INT),
    ("Plan A minus Plan B normal surplus", "=Plan_Comparison!$B$20", "CNY per month", "Plan_Comparison", INT),
    ("Plan A peak-month total costs", "=Monthly_Surplus!$C$24", "CNY per month", "Monthly_Surplus", INT),
    ("Plan A peak-month operating surplus", "=Monthly_Surplus!$C$26", "CNY per month", "Monthly_Surplus", INT),
    ("Plan A peak minus normal surplus", "=Monthly_Surplus!$D$42", "CNY per month", "Monthly_Surplus", INT),
    ("Plan A setup investment (normal plan)", "=Setup_Budget!$B$13", "CNY", "Setup_Budget", INT),
    ("Plan A cumulative setup incl. picking upgrade", "=Setup_Budget!$B$15", "CNY", "Setup_Budget", INT),
    ("Plan A remaining headroom", "=Setup_Budget!$B$17", "CNY", "Setup_Budget", INT),
    ("Plan B setup investment", "=Setup_Budget!$C$13", "CNY", "Setup_Budget", INT),
    ("Plan B remaining headroom", "=Setup_Budget!$C$17", "CNY", "Setup_Budget", INT),
    ("Case 1 three-month surplus, Plan A", "=Three_Month!$B$8", "CNY", "Three_Month", INT),
    ("Case 1 three-month surplus, Plan B", "=Three_Month!$C$8", "CNY", "Three_Month", INT),
    ("Case 1 after setup (labelled), Plan A", "=Three_Month!$B$10", "CNY", "Three_Month", INT),
    ("Case 1 after setup (labelled), Plan B", "=Three_Month!$C$10", "CNY", "Three_Month", INT),
    ("Case 2 three-month surplus, Plan A", "=Three_Month!$B$16", "CNY", "Three_Month", INT),
    ("Case 2 cumulative setup, Plan A", "=Three_Month!$B$20", "CNY", "Three_Month", INT),
    ("Case 2 after setup (labelled), Plan A", "=Three_Month!$B$21", "CNY", "Three_Month", INT),
    ("Rejected switch to Express at peak: cumulative setup", "=Setup_Budget!$B$21", "CNY", "Setup_Budget", INT),
    ("Rejected switch to Express at peak: extra monthly cost", "=Setup_Budget!$B$24", "CNY per month", "Setup_Budget", INT),
]
for i, (label, f, unit, sheet, fmt) in enumerate(keys, 1):
    rr = 4 + i
    for col, v in enumerate([i, label, f, unit, sheet], 1):
        c = kr.cell(row=rr, column=col, value=v); c.border = BOX
        if col == 3:
            c.number_format = fmt
            c.fill = RESULT_FILL

# order sheets as suggested in the checklist
order = ["Inputs", "Setup_Budget", "Monthly_Surplus", "Three_Month", "Capacity", "Stock", "Payment", "Options", "Plan_Comparison", "Funding", "Key_Results"]
wb._sheets = [wb[n] for n in order]
wb.save(OUT)
print("saved", OUT)
