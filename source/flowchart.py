"""Generate the swimlane transaction flowchart (Figure 1) as SVG."""
import sys
from html import escape

LANES = ["Customer", "Business (order desk, finance)", "Payment provider (Service A)", "In-house warehouse", "Delivery carrier"]
LW = 200          # lane width
TOP = 50          # header height
W = LW * len(LANES)
BW, BH = 188, 66  # box size
out = []


def cx(lane):
    return lane * LW + LW / 2


def text_block(x, y, lines, size=12.4, bold_first=True, color="#1d2733"):
    n = len(lines)
    start = y - (n - 1) * (size + 2) / 2 + size / 3
    s = []
    for i, ln in enumerate(lines):
        weight = "700" if (i == 0 and bold_first) else "400"
        s.append(f'<text x="{x}" y="{start + i * (size + 2):.1f}" font-size="{size}" font-weight="{weight}" text-anchor="middle" fill="{color}">{escape(ln)}</text>')
    return "\n".join(s)


boxes = {}


def box(key, lane, y, lines, kind="step", h=BH):
    x = cx(lane)
    fill, stroke, dash = {"step": ("#ffffff", "#3b5b85", ""),
                          "exc": ("#fff1f0", "#c0392b", 'stroke-dasharray="5,3"'),
                          "ok": ("#eef7ee", "#2e7d32", "")}[kind]
    out.append(f'<rect x="{x - BW / 2}" y="{y - h / 2}" width="{BW}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.4" {dash}/>')
    out.append(text_block(x, y, lines, bold_first=True, color="#8e2a1f" if kind == "exc" else "#1d2733"))
    boxes[key] = (x, y, BW / 2, h / 2)


def diamond(key, lane, y, lines, hw=97, hh=52):
    x = cx(lane)
    pts = f"{x},{y - hh} {x + hw},{y} {x},{y + hh} {x - hw},{y}"
    out.append(f'<polygon points="{pts}" fill="#fff8e1" stroke="#b7791f" stroke-width="1.6"/>')
    out.append(text_block(x, y, lines, size=11.2))
    boxes[key] = (x, y, hw, hh)


def edge(k, side):
    x, y, hw, hh = boxes[k]
    return {"l": (x - hw, y), "r": (x + hw, y), "t": (x, y - hh), "b": (x, y + hh)}[side]


def arrow(a, sa, b, sb, label=None, color="#3b5b85", dash=False, elbow="hv", lx=0, ly=0):
    x1, y1 = edge(a, sa)
    x2, y2 = edge(b, sb)
    if x1 == x2 or y1 == y2:
        d = f"M{x1},{y1} L{x2},{y2}"
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    elif elbow == "hv":
        d = f"M{x1},{y1} L{x2},{y1} L{x2},{y2}"
        mx, my = (x1 + x2) / 2, y1
    else:
        d = f"M{x1},{y1} L{x1},{y2} L{x2},{y2}"
        mx, my = x1, (y1 + y2) / 2
    ds = 'stroke-dasharray="5,3"' if dash else ""
    mk = "arrR" if color == "#c0392b" else ("arrG" if color == "#2e7d32" else "arr")
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.4" {ds} marker-end="url(#{mk})"/>')
    if label:
        out.append(f'<text x="{mx + lx}" y="{my - 4 + ly}" font-size="10" font-weight="700" text-anchor="middle" fill="{color}">{escape(label)}</text>')


def path(pts, color="#3b5b85", dash=False, label=None, lpos=None):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    ds = 'stroke-dasharray="5,3"' if dash else ""
    mk = "arrR" if color == "#c0392b" else ("arrG" if color == "#2e7d32" else "arr")
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.4" {ds} marker-end="url(#{mk})"/>')
    if label:
        out.append(f'<text x="{lpos[0]}" y="{lpos[1]}" font-size="9.5" font-weight="700" text-anchor="middle" fill="{color}">{escape(label)}</text>')


# ---------------- nodes
box("disp", 1, 95, ["1 Product display", "Listing per SKU (design-", "colour-variant); saleable stock"])
box("cord", 0, 180, ["2 Place order", "Selects one SKU, delivery", "address, event date"])
box("bord", 1, 180, ["2 Order R-xxx created", "Status 'Awaiting payment'", "1 unit reserved (A1)"])
box("cpay", 0, 265, ["3 Pay", "Card or digital wallet"])
box("ppay", 2, 265, ["3 Capture", "Transaction ID P-xx linked", "to R-xxx; signed notification"])
diamond("cp1", 1, 360, ["CP1 Payment match", "captured? CNY 120? CNY?", "R-xxx? only 1 capture?", "no other hold?"])
box("x1", 0, 360, ["Exception (order desk)", "Hold; query provider record;", "never release on screenshot;", "duplicate -> refund (step 9)"], kind="exc", h=76)
box("rel", 1, 460, ["Released for dispatch", "Status 'Paid - released'", "(does not wait for payout)"], kind="ok")
box("inv", 3, 460, ["4 Inventory handling", "Reserved -> allocated;", "pick list by SKU and bin"])
box("pick", 3, 550, ["5 Picking", "Pick SKU from bin"])
diamond("cp2", 3, 645, ["CP2 Pick check", "SKU + variant = order", "line? item intact?"])
box("x2", 4, 645, ["Exception (warehouse)", "Re-pick; damaged unit ->", "'on hold'; no stock ->", "order desk tells customer"], kind="exc", h=76)
box("pack", 3, 745, ["6 Pack and dispatch", "Protective box; tracking", "T-xx linked to R-xxx"])
box("coll", 4, 745, ["6 Collect", "Carrier scans T-xx;", "status 'Dispatched'"])
box("del", 4, 835, ["7 Delivery", "Quoted 1-3 working days", "after dispatch (not proven)"])
box("rcv", 0, 835, ["7 Receive parcel", "Checks item on arrival"])
box("ret", 0, 925, ["8 Return request", "Within 7 days of receipt;", "photos if damaged"])
box("rma", 1, 925, ["8 Return authorised", "RMA-xx linked to R-xxx,", "P-xx and SKU"])
box("rtrk", 4, 925, ["8 Return parcel", "New tracking T-yy", "linked to RMA-xx"])
diamond("cp3", 4, 1020, ["CP3 Return inspection", "SKU matches? unused", "and intact?"])
box("stk", 3, 1020, ["Stock status update", "Pass -> saleable;", "fail -> on hold / rejected"], kind="ok")
box("rreq", 1, 1110, ["9 Refund request", "Against original P-xx;", "amount <= captured amount"])
box("rpro", 2, 1110, ["9 Refund processed", "Refund ID; status", "confirmed 'success'"])
box("rinf", 0, 1110, ["9 Customer informed", "Refund ID and amount"])

# reconciliation band
out.append(f'<rect x="{LW + 14}" y="1170" width="{3 * LW - 28}" height="58" rx="6" fill="#e8f0fb" stroke="#3b5b85" stroke-width="1.6"/>')
out.append(text_block(LW + 1.5 * LW, 1199, ["Daily reconciliation (finance & admin officer, end of each working day)",
                                            "Order records <-> captures (P-xx) <-> refunds <-> payouts (3 working days after capture);",
                                            "integration exception list cleared or escalated before next day's release"], size=12))
boxes["rec"] = (LW + 1.5 * LW, 1199, 1.5 * LW - 14, 29)

# ---------------- edges
arrow("disp", "l", "cord", "t", elbow="hv")
arrow("cord", "r", "bord", "l")
arrow("cord", "b", "cpay", "t")
arrow("cpay", "r", "ppay", "l")
arrow("ppay", "b", "cp1", "r", elbow="vh")
arrow("cp1", "l", "x1", "r", label="No", color="#c0392b")
arrow("cp1", "b", "rel", "t", label="Yes", color="#2e7d32", lx=16, ly=10)
arrow("rel", "r", "inv", "l")
arrow("inv", "b", "pick", "t")
arrow("pick", "b", "cp2", "t")
arrow("cp2", "r", "x2", "l", label="No", color="#c0392b")
arrow("cp2", "b", "pack", "t", label="Yes", color="#2e7d32", lx=16, ly=8)
arrow("pack", "r", "coll", "l")
arrow("coll", "b", "del", "t")
arrow("del", "l", "rcv", "r")
arrow("rcv", "b", "ret", "t")
arrow("ret", "r", "rma", "l")
arrow("rma", "r", "rtrk", "l")
arrow("del", "b", "rtrk", "t", color="#c0392b", dash=True)
out.append('<text x="894" y="884" font-size="11" fill="#8e2a1f" text-anchor="end">Failed delivery / transit damage</text>')
arrow("rtrk", "b", "cp3", "t")
arrow("cp3", "l", "stk", "r", label="Result", color="#2e7d32", ly=-8)
x, y, hw, hh = boxes["stk"]
rq = boxes["rreq"]; rp = boxes["rpro"]
path([(x, y + hh), (x, 1062), (300, 1062), (300, rq[1] - rq[3])], label="Inspection result + RMA", lpos=(500, 1057))
path([(rq[0] + rq[2], 1098), (rp[0] - rp[2], 1098)])
path([(rp[0] - rp[2], 1124), (rq[0] + rq[2], 1124)])
arrow("rreq", "l", "rinf", "r")
arrow("rpro", "b", "rec", "t", dash=True)
arrow("rreq", "b", "rec", "t", dash=True)
H = 1250
lanes_svg = []
for i, name in enumerate(LANES):
    fill = "#f6f8fb" if i % 2 == 0 else "#ffffff"
    lanes_svg.append(f'<rect x="{i * LW}" y="0" width="{LW}" height="{H}" fill="{fill}" stroke="#c9d1dc"/>')
    lanes_svg.append(f'<rect x="{i * LW}" y="0" width="{LW}" height="{TOP}" fill="#1f3a5f"/>')
    lanes_svg.append(text_block(cx(i), TOP / 2, [name], size=11.5, color="#ffffff"))

defs = '''<defs>
<marker id="arr" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#3b5b85"/></marker>
<marker id="arrR" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#c0392b"/></marker>
<marker id="arrG" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#2e7d32"/></marker>
</defs>'''
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" font-family="Helvetica, Arial, sans-serif">{defs}{"".join(lanes_svg)}{"".join(out)}</svg>'
open(sys.argv[1], "w").write(svg)
print("ok", sys.argv[1])
