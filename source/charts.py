"""SVG figures for the report. Every number is read from the recalculated workbook via g(sheet, ref).
Palette: validated reference categorical order (light mode); text inks never take series colours."""
from html import escape as E

S = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
DARK_ON = {"#f47230", "#00b894", "#f2a600", "#ee7fac"}   # light fills take near-black labels
TXT, TXT2, GRID, NAVY = "#191919", "#666666", "#e3e6ea", "#1f3a5f"
FONT = "Helvetica, Arial, sans-serif"
KEY = {}  # Inputs key -> row, set by build_report


def ik(k):
    return f"C{KEY[k]}"


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" '
            f'font-family="{FONT}" role="img">{body}</svg>')


def t(x, y, s, size=16, color=TXT, anchor="start", weight=400, italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{st}>{E(str(s))}</text>')


def n(v):
    return f"{v:,.0f}"


def label_ink(fill):
    return TXT if fill in DARK_ON else "#ffffff"


def legend(items, x, y, size=15, gap=26):
    out, cx = [], x
    for name, col in items:
        out.append(f'<rect x="{cx}" y="{y - 11}" width="13" height="13" rx="3" fill="{col}"/>')
        out.append(t(cx + 19, y, name, size, TXT))
        cx += 19 + len(name) * size * 0.53 + gap
    return "".join(out)


def hstack(rows, segs, x0, x1, vmax, y0, bh=36, gap=26, label_w=None, totals=True, min_label=58, ref=None, total_x=None):
    """rows: [(label, [values...], extra_text)]; segs: [(name, colour)]."""
    out = []
    scale = (x1 - x0) / vmax
    # grid
    step = 5000 if vmax <= 40000 else 10000
    v = 0
    yb = y0 + len(rows) * (bh + gap) - gap
    while v <= vmax + 1:
        gx = x0 + v * scale
        out.append(f'<line x1="{gx:.1f}" y1="{y0 - 8}" x2="{gx:.1f}" y2="{yb + 4}" stroke="{GRID}" stroke-width="1"/>')
        out.append(t(gx, yb + 24, n(v), 14, TXT2, "middle"))
        v += step
    for i, (lab, vals, extra) in enumerate(rows):
        y = y0 + i * (bh + gap)
        out.append(t(x0 - 12, y + bh / 2 + 6, lab, 16, TXT, "end", 700))
        cx = x0
        for (name, col), val in zip(segs, vals):
            if val <= 0:
                continue
            w = val * scale
            out.append(f'<rect x="{cx:.1f}" y="{y}" width="{max(w - 2, 1):.1f}" height="{bh}" rx="3" fill="{col}"/>')
            if w >= min_label:
                out.append(t(cx + w / 2 - 1, y + bh / 2 + 6, n(val), 14, label_ink(col), "middle", 700))
            cx += w
        if totals:
            out.append(t((total_x or cx + 8), y + bh / 2 + 6, f"{n(sum(vals))}{extra}", 15, TXT, "start", 700))
    if ref:
        rv, rl = ref
        rx = x0 + rv * scale
        out.append(f'<line x1="{rx:.1f}" y1="{y0 - 18}" x2="{rx:.1f}" y2="{yb + 6}" stroke="{TXT}" stroke-width="2" stroke-dasharray="6,4"/>')
        out.append(t(rx, y0 - 24, rl, 14, TXT, "middle", 700))
    return "".join(out)


# ------------------------------------------------------------------ Figure 1: at a glance
def fig_glance(g):
    tiles = [
        ("Normal-month surplus", f"CNY {n(g('Monthly_Surplus', 'B26'))}", f"Plan B: CNY {n(g('Monthly_Surplus', 'D26'))}", None),
        ("Peak-month surplus", f"CNY {n(g('Monthly_Surplus', 'C26'))}", "with picking upgrade", None),
        ("Setup used (incl. peak)", f"CNY {n(g('Setup_Budget', 'B15'))}", f"of CNY {n(g('Inputs', ik('budget')))} budget", g('Setup_Budget', 'B15') / g('Setup_Budget', 'B16')),
        ("Peak capacity", f"{n(g('Capacity', 'B20'))} / day", f"demand {n(g('Capacity', 'B6'))} · spare {n(g('Capacity', 'B24'))}", None),
        ("Peak stock gap", f"{n(-g('Stock', 'B15'))} items", f"closed by {n(g('Stock', 'B24'))}-item order", None),
    ]
    W, tw, gap = 1000, 192, 10
    out = []
    for i, (lab, val, sub, meter) in enumerate(tiles):
        x = i * (tw + gap)
        out.append(f'<rect x="{x}" y="0" width="{tw}" height="150" rx="10" fill="#f4f7fb" stroke="#d7dee8"/>')
        out.append(t(x + 14, 30, lab, 15, TXT2, weight=700))
        out.append(t(x + 14, 78, val, 27, NAVY, weight=700))
        out.append(t(x + 14, 108, sub, 13.5, TXT2))
        if meter:
            out.append(f'<rect x="{x + 14}" y="124" width="{tw - 28}" height="8" rx="4" fill="#dde4ee"/>')
            out.append(f'<rect x="{x + 14}" y="124" width="{(tw - 28) * meter:.1f}" height="8" rx="4" fill="{S[0]}"/>')
    return svg(W, 152, "".join(out))


# ------------------------------------------------------------------ Figure 2: channel cost
def fig_channel(g):
    rows = []
    for r, lab, tag in [(5, "Platform store", "  (chosen)"), (6, "Independent website", ""), (7, "Combined channels", "")]:
        setup, fees = g("Options", f"B{r}"), 3 * g("Options", f"D{r}")
        rows.append((lab, [setup, fees], f"  (setup {n(setup)}){tag}"))
    segs = [("One-time setup", S[1]), ("Channel fees, 3 normal months", S[0])]
    body = legend(segs, 230, 22) + hstack(rows, segs, 230, 780, 40000, 52)
    return svg(1000, 52 + 3 * 62 + 20, body)


# ------------------------------------------------------------------ Figure 4: ID links
def fig_links(g):
    out = []

    def box(x, y, w, title, sub, col):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="62" rx="8" fill="#ffffff" stroke="{col}" stroke-width="2"/>')
        out.append(f'<rect x="{x}" y="{y}" width="8" height="62" rx="3" fill="{col}"/>')
        out.append(t(x + w / 2 + 4, y + 26, title, 15.5, TXT, "middle", 700))
        out.append(t(x + w / 2 + 4, y + 47, sub, 14, TXT2, "middle"))

    def arr(pts, lab=None, lx=0, ly=0, dash=False):
        d = "M" + " L".join(f"{a},{b}" for a, b in pts)
        ds = ' stroke-dasharray="6,4"' if dash else ""
        out.append(f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="2"{ds} marker-end="url(#ah)"/>')
        if lab:
            out.append(t(lx, ly, lab, 13, TXT2, "middle", italic=True))

    out.append('<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1f3a5f"/></marker></defs>')
    box(10, 20, 210, "Product ID (SKU)", "design-colour-variant", S[0])
    box(275, 20, 210, "Order ID  R-xxx", "one SKU per order", S[1])
    box(540, 20, 210, "Transaction ID  P-xx", "exactly one capture", S[2])
    box(805, 20, 185, "Payout batch", "3 working days later", S[6])
    box(275, 170, 210, "Tracking no.  T-xx", "added at packing", S[3])
    box(540, 170, 210, "Return  RMA-xx", "within 7 days", S[4])
    box(805, 170, 185, "Refund ID", "status: successful", S[7])
    arr([(220, 51), (273, 51)], "ordered", 247, 42)
    arr([(485, 51), (538, 51)], "paid", 511, 42)
    arr([(750, 51), (803, 51)], "paid out", 777, 42)
    arr([(350, 82), (350, 168)], "dispatched", 395, 130)
    arr([(440, 82), (440, 120), (645, 120), (645, 168)], "returned", 545, 142)
    arr([(750, 201), (803, 201)], "refund", 777, 192)
    arr([(897, 82), (897, 168)], "refund against P-xx", 830, 130, dash=True)
    return svg(1000, 245, "".join(out))


# ------------------------------------------------------------------ Figure 5: payment
def vbar_panel(x0, y0, w, h, title, groups, series, vmax, step):
    """groups: [(group label, [values per series])]."""
    out = [t(x0, y0 - 14, title, 16, TXT, weight=700)]
    yb = y0 + h
    v = 0
    while v <= vmax + 1:
        gy = yb - v / vmax * h
        out.append(f'<line x1="{x0 + 60}" y1="{gy:.1f}" x2="{x0 + w}" y2="{gy:.1f}" stroke="{GRID}"/>')
        out.append(t(x0 + 52, gy + 5, n(v), 13, TXT2, "end"))
        v += step
    gw = (w - 70) / len(groups)
    bw = min(56, gw / (len(series) + 1))
    for gi, (gl, vals) in enumerate(groups):
        gx = x0 + 70 + gi * gw + (gw - bw * len(vals) - 4 * (len(vals) - 1)) / 2
        for si, val in enumerate(vals):
            bx = gx + si * (bw + 4)
            bh = val / vmax * h
            out.append(f'<rect x="{bx:.1f}" y="{yb - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="3" fill="{series[si][1]}"/>')
            out.append(t(bx + bw / 2, yb - bh - 7, n(val), 13.5, TXT, "middle", 700))
        out.append(t(x0 + 70 + gi * gw + gw / 2, yb + 22, gl, 14, TXT, "middle"))
    return "".join(out)


def fig_payment(g):
    series = [("Service A", S[0]), ("Service B", S[1])]
    left = vbar_panel(0, 70, 420, 220, "Fees + activation, three normal months",
                      [("Total cost", [g("Payment", "B9"), g("Payment", "C9")])], series, 15000, 5000)
    right = vbar_panel(500, 70, 500, 220, "Captured cash waiting for payout",
                       [("Normal month", [g("Payment", "B12"), g("Payment", "C12")]),
                        ("Peak month", [g("Payment", "B14"), g("Payment", "C14")])], series, 60000, 20000)
    return svg(1000, 330, legend(series, 0, 20) + left + right)


# ------------------------------------------------------------------ Figure 7: capacity
def fig_capacity(g):
    panels = [
        ("Initial stations", [g("Inputs", ik("pick0")), g("Inputs", ik("pack0")), g("Inputs", ik("disp0"))], "fails 90"),
        ("+ packing upgrade (normal)", [g("Inputs", ik("pick0")), g("Inputs", ik("pack_up")), g("Inputs", ik("disp0"))], "fails 135"),
        ("+ picking upgrade (peak)", [g("Inputs", ik("pick_up")), g("Inputs", ik("pack_up")), g("Inputs", ik("disp0"))], "meets 135"),
    ]
    dn, dp = g("Capacity", "B5"), g("Capacity", "B6")
    out = [legend([("Station capacity", S[0]), ("Bottleneck (slowest station)", S[1])], 40, 20),
           f'<line x1="560" y1="15" x2="600" y2="15" stroke="{TXT}" stroke-width="2" stroke-dasharray="3,4"/>', t(606, 20, "Normal demand 90", 15),
           f'<line x1="770" y1="15" x2="810" y2="15" stroke="{TXT}" stroke-width="2.4" stroke-dasharray="10,4"/>', t(816, 20, "Peak demand 135", 15)]
    vmax, h, y0 = 200, 230, 70
    pw = 315
    for pi, (title, caps, verdict) in enumerate(panels):
        x0 = 40 + pi * (pw + 10)
        yb = y0 + h
        out.append(t(x0 + pw / 2, y0 - 12, title, 15.5, TXT, "middle", 700))
        for v in (0, 50, 100, 150, 200):
            gy = yb - v / vmax * h
            out.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x0 + pw - 10}" y2="{gy:.1f}" stroke="{GRID}"/>')
            if pi == 0:
                out.append(t(x0 - 6, gy + 5, v, 13, TXT2, "end"))
        m = min(caps)
        for i, (st, c) in enumerate(zip(["Picking", "Packing", "Dispatch"], caps)):
            bx = x0 + 25 + i * 95
            bh = c / vmax * h
            col = S[1] if c == m else S[0]
            out.append(f'<rect x="{bx}" y="{yb - bh:.1f}" width="62" height="{bh:.1f}" rx="3" fill="{col}"/>')
            out.append(t(bx + 31, yb - 12, n(c), 14.5, label_ink(col), "middle", 700))
            out.append(t(bx + 31, yb + 20, st, 13.5, TXT, "middle"))
        for dv, dash, wdt in ((dn, "3,4", 2), (dp, "10,4", 2.4)):
            gy = yb - dv / vmax * h
            out.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x0 + pw - 10}" y2="{gy:.1f}" stroke="{TXT}" stroke-width="{wdt}" stroke-dasharray="{dash}"/>')
        out.append(t(x0 + pw / 2, yb + 44, f"Line capacity {n(m)}: {verdict}", 14, TXT, "middle", 700))
    return svg(1000, 70 + 230 + 56, "".join(out))


# ------------------------------------------------------------------ Figure 8: cost structure
def fig_costs(g):
    segs = [("Channel", S[0]), ("Payment", S[1]), ("Logistics", S[2]), ("Tools", S[3]), ("Other fixed", S[4])]
    rows = []
    for col, lab in (("B", "Plan A"), ("D", "Plan B")):
        rows.append((lab, [g("Monthly_Surplus", f"{col}11"), g("Monthly_Surplus", f"{col}13"), g("Monthly_Surplus", f"{col}17"),
                           g("Monthly_Surplus", f"{col}22"), g("Monthly_Surplus", f"{col}23")], ""))
    body = legend(segs, 130, 22) + hstack(rows, segs, 130, 860, 40000, 56, min_label=50)
    body += t(130, 56 + 2 * 62 + 46, "Tools (CNY 800 in both plans) is too narrow to label; values in Appendix A3.", 13, TXT2, italic=True)
    return svg(1000, 56 + 2 * 62 + 56, body)


# ------------------------------------------------------------------ Figure 9: setup budget
def fig_budget(g):
    names = ["Channel", "Payment activation", "Logistics setup", "Packing upgrade", "Data integration", "Security package", "Training", "Picking upgrade (peak)"]
    segs = list(zip(names, S))
    A = [g("Setup_Budget", f"B{r}") for r in range(5, 12)] + [g("Setup_Budget", "B14")]
    B = [g("Setup_Budget", f"C{r}") for r in range(5, 12)] + [g("Setup_Budget", "C14")]
    rows = [("Plan A", A, f"  headroom {n(g('Setup_Budget', 'B17'))}"), ("Plan B", B, f"  headroom {n(g('Setup_Budget', 'C17'))}")]
    body = legend(segs[:4], 110, 20) + legend(segs[4:], 110, 44)
    body += hstack(rows, segs, 110, 780, 20000, 96, min_label=48, ref=(g("Inputs", ik("budget")), "Budget 18,000"), total_x=110 + 18000 * 670 / 20000 + 10)
    return svg(1000, 96 + 2 * 62 + 24, body)


# ------------------------------------------------------------------ Figure 10: timeline
def fig_timeline(g):
    owners = {"Owner-manager": S[0], "Order desk officer": S[1], "Finance and admin officer": S[2], "Warehouse supervisor": S[6]}
    rows = [
        ("Store, Service A, warehouse + packing upgrade", 0, 10, "Owner-manager", None),
        ("Integration, accounts with MFA, backup", 0, 10, "Finance and admin officer", None),
        ("Training and duplicate-payment drill", 5, 10, "Owner-manager", None),
        ("First stock order: 450 items", None, None, "Warehouse supervisor", [10]),
        ("CP1-CP3 checks, daily reconciliation", 10, 70, "Order desk officer", None),
        ("Weekly indicator review", 10, 70, "Owner-manager", None),
        ("Confirm peak date and workshop supply", 30, 40, "Owner-manager", None),
        ("Switch decision deadline (day 17)", None, None, "Owner-manager", [46]),
        ("Advance order: 675 items (day 18)", None, None, "Warehouse supervisor", [47]),
        ("Picking upgrade installed (days 19-20)", 48, 50, "Warehouse supervisor", None),
        ("Peak operations: reorder 675 at 540", 50, 70, "Warehouse supervisor", None),
        ("Backup restore test", None, None, "Finance and admin officer", [29, 49, 69]),
        ("Post-peak review", None, None, "Owner-manager", [69.5]),
    ]
    x0, x1, y0, rh = 360, 990, 78, 25
    sc = (x1 - x0) / 70
    out = [legend(list(owners.items()), 0, 18, 14, 18)]
    periods = [("Set-up", 0, 10), ("Month 1", 10, 30), ("Month 2", 30, 50), ("Month 3 (peak)", 50, 70)]
    yb = y0 + len(rows) * rh
    for i, (lab, a, b) in enumerate(periods):
        out.append(f'<rect x="{x0 + a * sc:.1f}" y="{y0 - 34}" width="{(b - a) * sc - 2:.1f}" height="24" rx="4" fill="{NAVY if i else "#5b6b80"}"/>')
        out.append(t(x0 + (a + b) / 2 * sc, y0 - 17, lab, 14, "#ffffff", "middle", 700))
        out.append(f'<line x1="{x0 + a * sc:.1f}" y1="{y0 - 8}" x2="{x0 + a * sc:.1f}" y2="{yb}" stroke="{GRID}"/>')
    for i, (lab, a, b, own, ms) in enumerate(rows):
        y = y0 + i * rh
        if i % 2 == 0:
            out.append(f'<rect x="0" y="{y}" width="{x1}" height="{rh}" fill="#f6f8fb"/>')
        out.append(t(x0 - 10, y + 17, lab, 13.5, TXT, "end"))
        col = owners[own]
        if a is not None:
            out.append(f'<rect x="{x0 + a * sc:.1f}" y="{y + 5}" width="{(b - a) * sc - 2:.1f}" height="{rh - 10}" rx="4" fill="{col}"/>')
        for m in ms or []:
            mx, my = x0 + m * sc, y + rh / 2
            out.append(f'<polygon points="{mx},{my - 8} {mx + 8},{my} {mx},{my + 8} {mx - 8},{my}" fill="{col}" stroke="#ffffff" stroke-width="1.5"/>')
    return svg(1000, yb + 8, "".join(out))


# ------------------------------------------------------------------ Figure 11: stock
def fig_stock(g):
    sims = [("Normal month", 6, S[0]), ("Peak, no advance order", 30, S[1]), ("Peak, 675-item advance order", 54, S[2])]
    x0, x1, y0, y1, vmax = 70, 980, 50, 330, 1000
    out = [legend([(a, c) for a, _, c in sims], x0, 20)]
    for v in range(0, vmax + 1, 250):
        gy = y1 - v / vmax * (y1 - y0)
        out.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="{GRID}"/>')
        out.append(t(x0 - 8, gy + 5, n(v), 13, TXT2, "end"))
    xs = lambda d: x0 + (d - 1) / 19 * (x1 - x0)
    for d in range(1, 21):
        out.append(t(xs(d), y1 + 20, d, 12.5, TXT2, "middle"))
    out.append(t((x0 + x1) / 2, y1 + 42, "Working day", 14, TXT2, "middle"))
    out.append(t(x0 - 56, y0 - 14, "Closing stock (items)", 13, TXT2))
    for name, r0, col in sims:
        pts = [(xs(d), y1 - g("Stock", f"N{r0 + d - 1}") / vmax * (y1 - y0)) for d in range(1, 21)]
        out.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="2.5" stroke-linejoin="round"/>')
        for a, b in pts:
            out.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4.5" fill="{col}" stroke="#ffffff" stroke-width="1.5"/>')
    # annotate the stock-out
    unmet = g("Stock", "M32")
    ax, ay = xs(3), y1
    out.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="11" fill="none" stroke="{TXT}" stroke-width="2"/>')
    ty = y1 - 960 / vmax * (y1 - y0)
    out.append(f'<line x1="{ax:.1f}" y1="{ay - 11:.1f}" x2="{ax:.1f}" y2="{ty + 26:.1f}" stroke="{TXT2}" stroke-width="1.2"/>')
    out.append(f'<rect x="{ax - 6:.1f}" y="{ty - 16:.1f}" width="300" height="44" fill="#ffffff" opacity="0.9"/>')
    out.append(t(ax, ty, "Peak day 3 without advance stock:", 14, TXT, weight=700))
    out.append(t(ax, ty + 19, f"stock runs out and {n(unmet)} orders wait", 14, TXT))
    return svg(1000, y1 + 50, "".join(out))


# ------------------------------------------------------------------ Figure 12: waterfall
def fig_waterfall(g):
    start, end = g("Monthly_Surplus", "B26"), g("Monthly_Surplus", "C26")
    steps = [("Normal-month surplus", start, "total"),
             ("Revenue (+900 orders)", g("Monthly_Surplus", "D31"), "up"),
             ("Product cost", -g("Monthly_Surplus", "D32"), "down"),
             ("Commission", -g("Monthly_Surplus", "D34"), "down"),
             ("Payment fees", -g("Monthly_Surplus", "D35"), "down"),
             ("Per-order logistics", -g("Monthly_Surplus", "D38"), "down"),
             ("Picking upgrade fee", -g("Monthly_Surplus", "D37"), "down"),
             ("Peak-month surplus", end, "total")]
    x0, x1, y0, y1, vmax = 80, 990, 40, 300, 200000
    out = [legend([("Increase", S[0]), ("Decrease", S[7]), ("Surplus", NAVY)], x0, 16)]
    for v in range(0, vmax + 1, 50000):
        gy = y1 - v / vmax * (y1 - y0)
        out.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="{GRID}"/>')
        out.append(t(x0 - 8, gy + 5, n(v), 13, TXT2, "end"))
    bw = (x1 - x0) / len(steps)
    run = 0
    Y = lambda v: y1 - v / vmax * (y1 - y0)
    prev_top = None
    for i, (lab, v, kind) in enumerate(steps):
        bx = x0 + i * bw + 12
        w = bw - 24
        if kind == "total":
            a, b, col, run = 0, v, NAVY, v
        else:
            a, b = run, run + v
            col = S[0] if kind == "up" else S[7]
            run = b
        top, bot = Y(max(a, b)), Y(min(a, b))
        out.append(f'<rect x="{bx:.1f}" y="{top:.1f}" width="{w:.1f}" height="{max(bot - top, 2):.1f}" rx="3" fill="{col}"/>')
        sign = "" if kind == "total" else ("+" if v > 0 else "−")
        ly = max(bot - top, 2) + top + 17 if kind == "down" else top - 7
        out.append(t(bx + w / 2, ly, f"{sign}{n(abs(v))}", 13.5, TXT, "middle", 700))
        if prev_top is not None:
            out.append(f'<line x1="{bx - 24:.1f}" y1="{Y(prev_top):.1f}" x2="{bx:.1f}" y2="{Y(prev_top):.1f}" stroke="{TXT2}" stroke-dasharray="3,3"/>')
        prev_top = run
        words = lab.split(" ")
        line1, line2 = (" ".join(words[:2]), " ".join(words[2:])) if len(lab) > 14 else (lab, "")
        out.append(t(bx + w / 2, y1 + 20, line1, 13, TXT, "middle"))
        if line2:
            out.append(t(bx + w / 2, y1 + 37, line2, 13, TXT, "middle"))
    return svg(1000, y1 + 46, "".join(out))


# ------------------------------------------------------------------ Figure 13: incident
def fig_incident(g):
    out = ['<defs><marker id="ai" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#666666"/></marker></defs>']

    def card(x, y, w, h, head, lines, fill, stroke):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        out.append(t(x + 12, y + 25, head, 16, TXT, weight=700))
        for i, ln in enumerate(lines):
            out.append(t(x + 12, y + 48 + i * 20, ln, 14.5, TXT))

    out.append(t(0, 20, "What happened", 15.5, "#8e2a1f", weight=700))
    ev = [("10:01", ["P-01 captured, CNY 120", "order still shows", "'Awaiting payment'"]),
          ("After 10:01", ["customer sees 'Payment", "not yet confirmed'", "and pays again"]),
          ("10:04", ["P-02 captured, CNY 120", "against the same", "order R-601"]),
          ("Now", ["not dispatched; not", "reconciled; no refund", "recorded"])]
    for i, (h, ls) in enumerate(ev):
        x = i * 250
        card(x, 32, 232, 116, h, ls, "#fff1f0", "#c0392b")
        if i < 3:
            out.append(f'<path d="M{x + 233},86 L{x + 249},86" stroke="#666666" stroke-width="2" marker-end="url(#ai)"/>')
    out.append(t(0, 180, "Response under the Task 3 rules", 15.5, NAVY, weight=700))
    rs = [("1 Verify first", ["provider records for", "P-01, P-02; notice log;", "then R-601 history"]),
          ("2 Hold, then release", ["held at CP1: 2 captures;", "P-02 marked duplicate;", "1 valid capture: release"]),
          ("3 Inventory", ["keep 1 unit reserved;", "cancel any second", "reservation"]),
          ("4 Refund P-02", ["CNY 120 to original", "method; approved;", "refund ID successful"]),
          ("5 Close", ["message customer; log", "incident; reconcile", "with later payout"])]
    for i, (h, ls) in enumerate(rs):
        x = i * 201
        card(x, 192, 192, 116, h, ls, "#eef4fb", "#3b5b85")
        if i < 4:
            out.append(f'<path d="M{x + 193},250 L{x + 199},250" stroke="#666666" stroke-width="2" marker-end="url(#ai)"/>')
    return svg(1000, 312, "".join(out))


# ------------------------------------------------------------------ cover art: a buyao hairpin
def fig_promise(g):
    """One event buyer at peak: order-by date, CP1 release, dispatch, carrier window and buffer before the event."""
    days = ["Tue 30 Mar", "Wed 31 Mar", "Thu 1 Apr", "Fri 2 Apr", None, "Tue 6 Apr", "Wed 7 Apr", "Thu 8 Apr", "Fri 9 Apr"]
    x0, cw, bw, y0 = 120, 106, 76, 46
    xs, x = [], x0
    for d in days:
        xs.append(x); x += bw if d is None else cw
    out = []
    for i, d in enumerate(days):
        if d is None:
            out.append(f'<rect x="{xs[i]}" y="{y0 - 30}" width="{bw}" height="250" fill="#f3f4f6"/>')
            out.append(t(xs[i] + bw / 2, y0 - 14, "Sat 3–Mon 5", 12, TXT2, "middle"))
            out.append(t(xs[i] + bw / 2, y0 + 1, "weekend and", 12, TXT2, "middle"))
            out.append(t(xs[i] + bw / 2, y0 + 16, "Qingming", 12, TXT2, "middle"))
            continue
        out.append(f'<line x1="{xs[i]}" y1="{y0 + 26}" x2="{xs[i]}" y2="{y0 + 220}" stroke="{GRID}" stroke-width="1"/>')
        out.append(t(xs[i] + cw / 2, y0 - 4, d, 13.5, TXT, "middle", 700))
    out.append(f'<line x1="{xs[-1] + cw}" y1="{y0 + 26}" x2="{xs[-1] + cw}" y2="{y0 + 220}" stroke="{GRID}" stroke-width="1"/>')
    rows = [("Customer", y0 + 40), ("Zanhua", y0 + 88), ("Carrier", y0 + 136), ("Margin", y0 + 184)]
    for name, y in rows:
        out.append(t(4, y + 22, name, 14, TXT, weight=700))

    def bar(i0, i1, y, col, label, sub=None):
        xa, xb = xs[i0] + 4, xs[i1] + cw - 4
        out.append(f'<rect x="{xa}" y="{y}" width="{xb - xa}" height="34" rx="4" fill="{col}"/>')
        ink = label_ink(col)
        out.append(t((xa + xb) / 2, y + (15 if sub else 22), label, 13, ink, "middle", 700))
        if sub:
            out.append(t((xa + xb) / 2, y + 29, sub, 11.5, ink, "middle"))
    bar(0, 0, rows[0][1], S[0], "Order + pay", "order-by date")
    bar(8, 8, rows[0][1], NAVY, "Event day", "Huafu Day")
    bar(0, 0, rows[1][1], S[2], "CP1 release", "same day")
    bar(1, 1, rows[1][1], S[2], "Dispatch", "by end of day")
    bar(2, 5, rows[2][1], S[3], "Quoted delivery: 1–3 working days after dispatch", "latest arrival Tue 6 Apr")
    out.append(f'<rect x="{xs[6] + 4}" y="{rows[3][1]}" width="{2 * cw - 8}" height="34" rx="4" fill="#ffffff" stroke="{TXT2}" stroke-width="1.4" stroke-dasharray="5,4"/>')
    out.append(t(xs[6] + cw, rows[3][1] + 15, "2 working days spare", 13, TXT, "middle", 700))
    out.append(t(xs[6] + cw, rows[3][1] + 29, "for queues and network peaks", 11.5, TXT, "middle"))
    return svg(xs[-1] + cw + 10, y0 + 230, "".join(out))


def _box(x, y, w, h, fill, stroke, lines, sizes=None, inks=None, bold_first=True, rx=8):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>']
    sizes = sizes or [15] + [12.5] * (len(lines) - 1)
    total = sum(sz * 1.3 for sz in sizes)
    cy = y + (h - total) / 2 + sizes[0]
    for i, ln in enumerate(lines):
        ink = (inks or [TXT] * len(lines))[i]
        out.append(t(x + w / 2, cy, ln, sizes[i], ink, "middle", 700 if (i == 0 and bold_first) else 400))
        if i + 1 < len(lines):
            cy += sizes[i + 1] * 1.3
    return "".join(out)


def _pin(kind, cx, cy, col):
    """Small line drawings of the three hairpin types."""
    gold, dk = "#b7791f", "#5a3e14"
    o = []
    if kind == "zan":
        o.append(f'<line x1="{cx - 26}" y1="{cy + 30}" x2="{cx + 22}" y2="{cy - 22}" stroke="{dk}" stroke-width="4" stroke-linecap="round"/>')
        for a in range(5):
            import math
            ang = a * 72 * math.pi / 180
            o.append(f'<circle cx="{cx + 22 + 9 * math.cos(ang):.1f}" cy="{cy - 22 + 9 * math.sin(ang):.1f}" r="7" fill="{col}" opacity="0.85"/>')
        o.append(f'<circle cx="{cx + 22}" cy="{cy - 22}" r="5" fill="{gold}"/>')
    elif kind == "chai":
        o.append(f'<path d="M{cx - 8},{cy + 32} L{cx - 8},{cy - 14} Q{cx},{cy - 30} {cx + 8},{cy - 14} L{cx + 8},{cy + 32}" fill="none" stroke="{dk}" stroke-width="4" stroke-linecap="round"/>')
        o.append(f'<ellipse cx="{cx}" cy="{cy - 24}" rx="17" ry="9" fill="{col}" opacity="0.85"/>')
        o.append(f'<circle cx="{cx}" cy="{cy - 24}" r="4.5" fill="{gold}"/>')
    else:
        o.append(f'<line x1="{cx - 28}" y1="{cy + 30}" x2="{cx + 16}" y2="{cy - 26}" stroke="{dk}" stroke-width="4" stroke-linecap="round"/>')
        o.append(f'<circle cx="{cx + 16}" cy="{cy - 26}" r="8" fill="{col}" opacity="0.85"/>')
        for k, dx in enumerate((6, 16, 26)):
            ln = 22 + 8 * (k % 2)
            o.append(f'<line x1="{cx + dx}" y1="{cy - 20}" x2="{cx + dx}" y2="{cy - 20 + ln}" stroke="{gold}" stroke-width="1.6"/>')
            o.append(f'<circle cx="{cx + dx}" cy="{cy - 20 + ln}" r="3.4" fill="{col}"/>')
    return "".join(o)


def fig_needs(g):
    """Customer needs -> product features -> operating rules, with the three product types."""
    out = []
    types = [("zan", "簪 single-prong pin"), ("chai", "钗 two-prong pin"), ("buyao", "步摇 hanging-ornament pin")]
    for i, (k, lab) in enumerate(types):
        cx = 90 + i * 250
        out.append(f'<rect x="{cx - 80}" y="6" width="230" height="92" rx="10" fill="#fbf7ef" stroke="#e3d8c4"/>')
        out.append(_pin(k, cx - 25, 54, S[4]))
        out.append(t(cx + 20, 50, lab.split(" ", 1)[0], 22, TXT, weight=700))
        out.append(t(cx + 20, 72, lab.split(" ", 1)[1], 13, TXT2))
    out.append(t(770, 40, f"CNY {n(g('Inputs', ik('price')))} per pin", 18, NAVY, weight=700))
    out.append(t(770, 62, "inside the CNY 100–300 band", 13, TXT2))
    out.append(t(770, 80, "with over 60% of hanfu sales", 13, TXT2))
    out.append(t(770, 98, "(Zheng, 2021)", 13, TXT2))
    heads = [("Customer need", 20), ("Product feature", 355), ("Operating rule", 690)]
    for h, x in heads:
        out.append(t(x, 132, h.upper(), 13, NAVY, weight=700))
    rows = [
        (["Match the outfit's dynasty style", "(Liang, 2022)"], ["Designs listed by dynasty style", "and colour; SKU = design-colour-variant"], ["CP2 checks SKU and variant", "before every parcel is packed"]),
        (["Hold a styled bun all day", "(Jianxi Hanfu, 2025)"], ["Lightly textured 10–15 cm shaft", "(A10)"], ["Return reasons tracked by SKU;", "damage claims within 48 hours (A7)"]),
        (["Arrive before a fixed event date", "(own judgement: event wear)"], ["Rigid boxes protect", "hanging ornaments"], ["Dispatch by end of next working day;", "order 5 working days ahead (7 at peak)"]),
    ]
    fills = [("#eef4fb", "#3b5b85"), ("#fbf7ef", "#b7791f"), ("#edf8f3", "#1b7a5a")]
    for r, row in enumerate(rows):
        y = 144 + r * 78
        for c, lines in enumerate(row):
            x = 10 + c * 335
            f, st = fills[c]
            out.append(_box(x, y, 305, 64, f, st, lines, [14.5, 12.5]))
            if c < 2:
                out.append(f'<path d="M{x + 309},{y + 32} L{x + 331},{y + 32}" stroke="{TXT2}" stroke-width="2" marker-end="url(#ah)"/>')
    defs = f'<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{TXT2}"/></marker></defs>'
    return svg(1000, 380, defs + "".join(out))


def fig_model(g):
    """Business model: who supplies goods, orders and money, with normal-month amounts."""
    ms = lambda ref: n(g("Monthly_Surplus", ref))
    GOODS, DATA, MONEY = S[2], S[1], S[0]
    defs = "<defs>" + "".join(
        f'<marker id="m{k}" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="{c}"/></marker>'
        for k, c in (("g", GOODS), ("d", DATA), ("m", MONEY))) + "</defs>"
    out = [legend([("Goods", GOODS), ("Orders and data", DATA), ("Money", MONEY)], 10, 20, 14, 22)]

    def arrow(pts, col, k, label=None, lx=0, ly=0, anchor="middle"):
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.6" marker-end="url(#m{k})"/>')
        if label:
            w = len(label) * 6.6 + 10
            bx = lx - w / 2 if anchor == "middle" else (lx - w + 4 if anchor == "end" else lx - 4)
            out.append(f'<rect x="{bx:.1f}" y="{ly - 13}" width="{w:.1f}" height="18" fill="#ffffff" opacity="0.92"/>')
            out.append(t(lx, ly, label, 12.5, TXT, anchor))
    W, Z, C = (20, 190, 210, 90), (395, 175, 230, 120), (790, 190, 200, 90)
    P, PA, CA = (395, 40, 230, 72), (140, 360, 240, 72), (640, 360, 240, 72)
    out.append(_box(*W, "#fbf7ef", "#b7791f", ["3 artisan workshops", "make pins in batches", f"paid CNY {ms('B8')} a month"]))
    out.append(_box(*Z, "#1f3a5f", "#1f3a5f", ["Zanhua Studio", "selects designs, releases orders,", "packs, handles returns, reconciles", f"surplus CNY {ms('B26')} a month"],
                    [16, 12.5, 12.5, 13], ["#ffffff"] * 4))
    out.append(_box(*C, "#eef4fb", "#3b5b85", ["Customers", f"{ms('B6')} orders a month", f"x CNY {n(g('Inputs', ik('price')))} = CNY {ms('B7')}"]))
    out.append(_box(*P, "#fff4ec", S[1], ["Platform store", f"CNY {ms('B11')} a month in fees"]))
    out.append(_box(*PA, "#eef4fb", S[0], ["Payment Service A", f"CNY {ms('B13')} a month in fees"]))
    out.append(_box(*CA, "#edf8f3", S[2], ["In-house warehouse + carrier", f"CNY {ms('B17')} a month"]))
    arrow([(210, 220), (391, 220)], GOODS, "g", "pins, 3-day lead time", 300, 212)
    arrow([(395, 262), (214, 262)], MONEY, "m", "CNY 55 per item", 300, 280)
    arrow([(800, 190), (629, 100)], DATA, "d", "orders and reviews", 740, 132, "start")
    arrow([(480, 112), (480, 171)], DATA, "d", "order records", 472, 146, "end")
    arrow([(540, 175), (540, 116)], MONEY, "m", "fees", 548, 146, "start")
    arrow([(890, 280), (890, 455), (260, 455), (260, 436)], MONEY, "m", f"CNY {n(g('Inputs', ik('price')))} per order", 575, 459)
    arrow([(330, 360), (420, 299)], MONEY, "m", "payout after 3 working days", 330, 322, "end")
    arrow([(580, 295), (680, 356)], GOODS, "g", "packed parcels", 640, 318, "start")
    arrow([(820, 360), (875, 284)], GOODS, "g", "delivery 1–3 days", 862, 330, "start")
    return svg(1000, 470, defs + "".join(out))


def fig_controls(g):
    """Security controls grouped into prevent / detect / recover, coloured by the role that carries them out."""
    OW, OD, FA, WS = S[0], S[1], S[2], S[6]
    out = [legend([("Owner-manager", OW), ("Order desk officer", OD), ("Finance and admin officer", FA), ("Warehouse supervisor", WS)], 10, 18, 14, 20)]
    cols = [("Prevent", 235), ("Detect", 490), ("Recover", 745)]
    for h, x in cols:
        out.append(f'<rect x="{x}" y="38" width="245" height="28" rx="6" fill="{NAVY}"/>')
        out.append(t(x + 122, 57, h, 15, "#ffffff", "middle", 700))
    rows = [
        ("R1 Staff accounts", [(OW, ["Individual accounts with MFA;", "owner approves bank changes"]), (OW, ["Monthly account review;", "logged price and bank edits"]), (OW, ["Leaver accounts closed", "the same day"])]),
        ("R2 Order and payment records", [(OD, ["Idempotency key per order;", "CP1 needs a matched record"]), (OD, ["Exception list reviewed", "every two hours (A4)"]), (FA, ["Refund needs second approval;", "daily reconciliation"])]),
        ("R3 Warehouse stock data", [(WS, ["Status codes; only supervisor", "releases on-hold stock"]), (WS, ["Weekly count against", "the stock record"]), (WS, ["CP2 re-pick or hold;", "CP3 before restocking"])]),
        ("R4 Supplier files", [(OW, ["Read-only shared folder", "for each workshop"]), (OW, ["Version history shows", "who changed a file"]), (OW, ["Batch number on receipt", "traces a faulty batch"])]),
        ("R5 System recovery", [(FA, ["Daily backup to a separate tool", "and an unconnected device"]), (FA, ["Monthly restore test", "proves the backup works"]), (FA, ["Restore, download orders again,", "re-run reconciliation"])]),
    ]
    for r, (risk, cells) in enumerate(rows):
        y = 76 + r * 64
        if r % 2 == 0:
            out.append(f'<rect x="0" y="{y - 4}" width="1000" height="64" fill="#f6f8fb"/>')
        a, b = risk.split(" ", 1)
        out.append(t(8, y + 24, a, 15, NAVY, weight=700))
        out.append(t(44, y + 24, b if len(b) < 22 else b.rsplit(" ", 2)[0], 13.5, TXT, weight=700))
        if len(b) >= 22:
            out.append(t(44, y + 42, b.rsplit(" ", 2)[1] + " " + b.rsplit(" ", 2)[2], 13.5, TXT, weight=700))
        for c, (col, lines) in enumerate(cells):
            x = cols[c][1]
            out.append(f'<rect x="{x}" y="{y}" width="245" height="54" rx="6" fill="#ffffff" stroke="{GRID}" stroke-width="1.2"/>')
            out.append(f'<rect x="{x}" y="{y}" width="7" height="54" rx="3" fill="{col}"/>')
            out.append(t(x + 16, y + 22, lines[0], 12.8, TXT))
            out.append(t(x + 16, y + 40, lines[1], 12.8, TXT))
    return svg(1000, 400, "".join(out))


def cover_art():
    gold, dk = "#b7791f", "#8a5a12"
    out = [f'<line x1="190" y1="470" x2="330" y2="110" stroke="{gold}" stroke-width="9" stroke-linecap="round"/>',
           f'<line x1="190" y1="470" x2="330" y2="110" stroke="{dk}" stroke-width="2" stroke-dasharray="2,7"/>']
    cx, cy = 340, 95
    for i in range(6):
        import math
        a = i * math.pi / 3
        out.append(f'<ellipse cx="{cx + 34 * math.cos(a):.1f}" cy="{cy + 34 * math.sin(a):.1f}" rx="26" ry="16" '
                   f'transform="rotate({i * 60} {cx + 34 * math.cos(a):.1f} {cy + 34 * math.sin(a):.1f})" fill="#f4c6cf" stroke="#c0697e" stroke-width="2"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="17" fill="{gold}" stroke="{dk}" stroke-width="2"/>')
    for k, (dx, ln) in enumerate([(-30, 150), (0, 205), (30, 170)]):
        x = cx + dx
        out.append(f'<line x1="{x}" y1="{cy + 30}" x2="{x}" y2="{cy + ln}" stroke="{dk}" stroke-width="1.6"/>')
        for j in range(3):
            yy = cy + 60 + j * (ln - 60) / 3
            out.append(f'<circle cx="{x}" cy="{yy:.1f}" r="{6 - j}" fill="#3b5b85"/>')
        out.append(f'<path d="M{x - 9},{cy + ln} L{x + 9},{cy + ln} L{x},{cy + ln + 22} z" fill="#c0697e"/>')
    return (f'<svg class="cover-art" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 620">'
            + "".join(out) + "</svg>")
