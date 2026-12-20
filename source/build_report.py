"""Assemble the report from report_body.html. Every calculated number and every chart is pulled
from the recalculated workbook. Then: word count, number cross-check, two-pass PDF with contents page numbers.
Usage: build_report.py XLSX BODY FLOW_SVG OUT_HTML OUT_PDF CSS SCREENSHOT_PNG"""
import re, sys, base64, html as H
import formulas, openpyxl, pypdfium2
from playwright.sync_api import sync_playwright
import charts

XLSX, BODY, SVG, OUT_HTML, OUT_PDF, CSSF, SHOT = sys.argv[1:8]

# ------------------------------------------------------------ workbook values
sol = formulas.ExcelModel().loads(XLSX).finish().calculate()
V = {}
for k, v in sol.items():
    m = re.match(r"'\[.*\](.*)'!([A-Z]+\d+)$", k)
    if m:
        try:
            V[(m.group(1).upper(), m.group(2))] = v.value[0][0]
        except Exception:
            pass
wb = openpyxl.load_workbook(XLSX)
for row in wb["Inputs"].iter_rows(min_row=5):
    if row[0].value and row[2].value is not None:
        charts.KEY[row[0].value] = row[0].row


def raw(sheet, ref):
    c = wb[sheet][ref]
    if isinstance(c.value, str) and c.value.startswith("="):
        return V.get((sheet.upper(), ref))
    return c.value


def g(sheet, ref):
    return float(raw(sheet, ref))


def fmt(sheet, ref):
    c = wb[sheet][ref]
    v = raw(sheet, ref)
    if v is None:
        return ""
    if isinstance(v, str):
        return H.escape(v)
    nf = c.number_format
    try:
        f = float(v)
    except Exception:
        return H.escape(str(v))
    if "%" in nf:
        return f"{f:.1%}"
    if "0.00" in nf:
        return f"{f:,.2f}"
    return f"{round(f):,}" if abs(f - round(f)) < 1e-6 else f"{f:,.2f}"


def table(caption, headers, rows, cls=""):
    h = [f'<table class="{cls}"><caption>{caption}</caption><thead><tr>']
    h += [f"<th>{x}</th>" for x in headers]
    h.append("</tr></thead><tbody>")
    for r in rows:
        h.append("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>")
    h.append("</tbody></table>")
    return "".join(h)


def sheet_rows(sheet, r1, r2, cols, skip_empty=True):
    rows = []
    for r in range(r1, r2 + 1):
        vals = [fmt(sheet, f"{c}{r}") for c in cols]
        if skip_empty and not any(vals):
            continue
        rows.append(vals)
    return rows


T = {}
# ------------------------------------------------------------ main-text tables
T["TABLE_LINKS"] = table(
    "Table 1. Record links and information passed between stages",
    ["Stage", "Record and ID links", "Information passed on"],
    [["1 Display", "Listing: product ID (SKU) = design-colour-variant", "SKU, CNY 120 price, saleable quantity"],
     ["2 Ordering", "Order R-xxx &harr; one SKU", "Order ID, SKU, amount, currency, address, event date"],
     ["3 Payment", "Capture P-xx &harr; R-xxx", "Transaction ID, status, amount, currency, time"],
     ["4 Inventory", "Stock record: SKU reserved &rarr; allocated to R-xxx", "R-xxx, SKU, bin location"],
     ["5 Picking", "Pick list R-xxx &harr; SKU &harr; bin", "Picked SKU, picker, CP2 result"],
     ["6 Dispatch", "Shipment T-xx &harr; R-xxx", "Tracking number, dispatch time"],
     ["7 Delivery", "Carrier scans on T-xx", "Delivered or failed status"],
     ["8 Returns", "RMA-xx &harr; R-xxx &harr; P-xx &harr; SKU; return tracking T-yy", "Reason, photos, CP3 result"],
     ["9 Refunds", "Refund ID &harr; P-xx &harr; R-xxx", "Amount, refund status"]])

T["TABLE_CHECKPOINTS"] = table(
    "Table 2. Checkpoints: who handles a failed check, records examined, conditions to continue",
    ["Checkpoint", "Failed check handled by", "Records examined", "Conditions before the process continues"],
    [["CP1 Payment release", "Order desk officer (finance and admin officer approves any refund)",
      "Provider capture record P-xx, order R-xxx, integration exception list",
      "Status captured; CNY 120; currency CNY; references R-xxx; exactly one capture; no other hold. Never a screenshot or unmatched notification"],
     ["CP2 Pick check", "Warehouse supervisor",
      "Pick list, order line SKU, stock record, item condition",
      "SKU and variant match; item intact; stock record updated. Otherwise re-pick, set the unit on hold, or the order desk contacts the customer"],
     ["CP3 Return inspection", "Warehouse supervisor (inspection); order desk officer (refund)",
      "RMA-xx, original R-xxx and P-xx, return tracking, photos, the item",
      "SKU matches RMA; within 7 days; unused in original packaging, or damage confirmed. Then stock status set and refund raised"]])

T["TABLE_LOGISTICS"] = table(
    "Table 3. Logistics comparison (CNY; capacity in orders per working day; Options and Capacity sheets)",
    ["Arrangement", "Setup incl. required upgrade", "Monthly cost, normal", "Capacity, normal", "Monthly cost, peak", "Capacity, peak", "Meets 135/day?", "Quoted delivery", "Packing and returns"],
    [[fmt("Options", f"A{r}"), fmt("Options", f"B{r}") + (f" ({fmt('Options', 'B16')} with peak upgrade)" if r == 11 else ""), fmt("Options", f"C{r}"), fmt("Options", f"D{r}"), fmt("Options", f"F{r}"), fmt("Options", f"G{r}"), fmt("Options", f"H{r}"), q, pr]
     for r, q, pr in [(11, "1&ndash;3 working days after dispatch, plus internal queue", "Own packing standard; returns inspected on site"),
                      (12, "3&ndash;5 working days after acceptance", "Provider packs; returns handled by provider"),
                      (13, "1&ndash;2 working days after acceptance", "Provider packs; returns handled by provider")]], cls="small")

T["TABLE_SECURITY"] = table(
    "Table 4. Security risk and control table",
    ["Area and risk", "Data or activity protected", "How it could arise", "Possible impact", "Control", "Who", "Remaining limitation"],
    [["R1 Staff accounts", "Seller back end, payout bank details, prices", "One shared login; password taken by a fake 'platform notice' message", "Payout account or prices changed; orders cancelled", "Individual accounts with MFA; owner approves bank-detail changes; leaver accounts closed same day", "Owner-manager", "MFA cannot stop misuse by a logged-in insider; depends on platform permissions (A11)"],
     ["R2 Order and payment records", "Release status; refunds", "Order marked paid from a screenshot; refund raised on the wrong P-xx", "Goods sent unpaid; double refund", "CP1 releases only on a matched provider record; refunds need second approval; status changes logged", "Order desk officer; finance and admin officer reviews logs daily", "Logs detect after the event; sync delays still need manual checks"],
     ["R3 Warehouse stock data", "Saleable stock count", "Returns or damaged items restocked before inspection; count errors", "Overselling; late or damaged piece for an event", "Status codes (saleable, reserved, on hold, uninspected); only supervisor releases on-hold stock; weekly count", "Warehouse supervisor", "Manual entries can still be wrong; no barcode scanning"],
     ["R4 Supplier files", "Design files, batch records, supplier prices", "Files sent through personal chat; a workshop overwrites or forwards them", "Designs copied; faulty batch cannot be traced", "Shared folder, read-only per workshop, version history; batch number recorded on receipt", "Owner-manager", "A downloaded file can still be copied"],
     ["R5 System recovery", "Order, stock and reconciliation files", "Laptop lost or failed; ransomware", "Cannot reconcile or trace orders; dispatch delayed", "Daily backup to separate tool and an unconnected device; monthly restore test", "Finance and admin officer", "Up to one day of data re-entered from platform and provider records"]], cls="small")

T["TABLE_PLANS"] = table(
    "Table 5. Comparison of the two candidate plans on the same basis (Plan_Comparison sheet)",
    ["Measure", "Plan A (selected)", "Plan B", "Unit"],
    sheet_rows("Plan_Comparison", 5, 20, ["A", "B", "C", "D"]) +
    [["Security responsibility", "Platform runs store HTTPS; staff accounts, roles, logs, backups by Zanhua", "Zanhua runs website HTTPS certificate and checkout page, plus the same account, log and backup controls", ""],
     ["Peak-month change needed", "Picking upgrade: +CNY 1,500 setup, +CNY 800 a month", "None (160 &ge; 135)", ""],
     ["Service trade-off", "Own packing of fragile items; slower, less controlled delivery; 5-order peak margin", "Faster quoted delivery; packing quality depends on 3PL (A9); full customer data", ""]], cls="small")

T["TABLE_KPI"] = table(
    "Table 7. Performance and fulfilment indicators (targets are internal; no historical rate exists)",
    ["Indicator", "How it is measured", "Records used", "Owner", "Internal target"],
    [["Dispatch within promise", "Released orders dispatched by end of next working day &divide; released orders", "CP1 release time, dispatch scan", "Warehouse supervisor", "&ge; 98%, reviewed after month 1"],
     ["Open payment exceptions", "Unmatched or duplicate captures open longer than one working day", "Exception list, daily reconciliation", "Finance and admin officer", "0"],
     ["Wrong-variant shipments", "Wrong SKU or variant sent, per 1,000 orders", "CP2 records, return reasons", "Warehouse supervisor", "Month 1 baseline, then falling"],
     ["Return-to-refund time", "Working days from return receipt to refund shown as successful", "RMA, refund ID status", "Order desk officer", "&le; 3 working days (legal limit 7 days)"],
     ["Packing backlog", "Paid orders not packed at end of day", "Order and pack records", "Warehouse supervisor", "Escalate if above 0 two days running"],
     ["Stock record accuracy", "Weekly count minus system record, by SKU", "Count sheets, stock record", "Warehouse supervisor", "No unexplained difference"],
     ["Delivery time after dispatch", "Working days from dispatch scan to delivery scan", "Carrier tracking", "Order desk officer", "Compared with the quoted 1&ndash;3 days; feeds the switch condition"]], cls="small")

T["TABLE_PEAK"] = table(
    "Table 8. Plan A peak month against normal month (CNY per month; Monthly_Surplus sheet)",
    ["Line", "Normal", "Peak", "Change", "Reason"],
    sheet_rows("Monthly_Surplus", 31, 42, ["A", "B", "C", "D", "E"]), cls="small")

T["TABLE_IMPL"] = table(
    "Table D1. Three-month implementation plan in detail",
    ["Period", "Actions", "Responsible"],
    [["Before month 1", "Open platform store; activate Service A; set up warehouse with packing upgrade; configure integration; set up accounts, MFA, roles and backup; staff training and duplicate-payment drill; place first 450-item order before work on day 1", "Owner-manager; order desk officer; finance and admin officer"],
     ["Month 1", "Run CP1&ndash;CP3 and daily reconciliation; reorder 450 items at 360; weekly indicator review; record dispatch-to-delivery times; restore test on day 20", "Order desk officer; warehouse supervisor; finance and admin officer"],
     ["Month 2", "Confirm peak date and workshop supply (A5); decide the switch condition by day 17; advance order of 675 items before work on day 18; picking upgrade on days 19&ndash;20 (A2); publish order-by dates; restore test", "Owner-manager; warehouse supervisor"],
     ["Month 3 (peak)", "Reorder 675 at 540; hourly packing monitoring; exception list every two hours; restore test; post-peak review of indicators and the switch condition", "Warehouse supervisor; order desk officer; owner-manager"]], cls="small")

F = fmt


def n0(v):
    return f"{round(v):,}"


T["TABLE_COSTSPLIT"] = table(
    "Table 6. Cost structure excluding product purchases (CNY 55 per order in both plans; Plan_Comparison sheet)",
    ["Plan", "Fixed cost per month, normal", "Variable cost per order", "Fixed cost per month, with peak upgrade", "Monthly capacity, normal / peak configuration"],
    [["Plan A (selected)", F("Plan_Comparison", "B23"), F("Plan_Comparison", "B24"), F("Plan_Comparison", "B26"), F("Plan_Comparison", "B30") + " / " + F("Plan_Comparison", "B31")],
     ["Plan B", F("Plan_Comparison", "C23"), F("Plan_Comparison", "C24"), F("Plan_Comparison", "C26") + " (no upgrade needed)", F("Plan_Comparison", "C30") + " / " + F("Plan_Comparison", "C31")],
     ["Result", "A lower by " + n0(raw("Plan_Comparison", "C23") - raw("Plan_Comparison", "B23")), "A lower by " + F("Plan_Comparison", "B28"),
      "A higher by " + F("Plan_Comparison", "B27") + "; A cheaper above " + F("Plan_Comparison", "B29") + " orders a month", "Above " + F("Plan_Comparison", "B31") + " orders a month only Plan B has capacity"]], cls="small")

T["TABLE_FUNDING"] = table(
    "Table 9. Additional funding needed beyond the CNY 18,000 setup budget (CNY; Funding sheet)",
    ["Item", "Plan A", "Plan B", "When it is needed"],
    sheet_rows("Funding", 5, 8, ["A", "B", "C", "D"]), cls="small")

T["TABLE_RECON"] = table(
    "Table 10. Worked reconciliation for order R-601 (CNY; illustrative IDs from Scenario 2)",
    ["Record", "ID", "Amount", "Matched to", "Status when reconciled", "Action"],
    [["Order", "R-601", "120", "P-01", "Held at CP1, then released once P-02 was recorded as a duplicate", "Dispatch by end of next working day"],
     ["Capture (10:01)", "P-01", "120", "R-601", "Valid: payment of record", "None"],
     ["Capture (10:04)", "P-02", "120", "R-601", "Duplicate", "Refund raised by order desk officer; approved by finance and admin officer"],
     ["Refund", "RF-601", "&minus;120", "P-02", "Successful (provider record)", "Customer told the amount and refund ID"],
     ["Net for R-601, capture day", "&ndash;", "120", "R-601 order value", "Balanced: one sale, one refund", "Cleared from the exception list"],
     ["Payout, 3 working days later", "Payout batch", "120 for R-601 before provider fees", "P-01 + P-02 &minus; RF-601", "Matched to provider statement", "Any difference escalated before next release"]], cls="small")

T["TABLE_DECISIONS"] = table(
    "Table 11. Decision log: each choice, the best rejected alternative and the number that decided it",
    ["Decision", "Chosen", "Best rejected alternative", "Deciding number (workbook)"],
    [["Sales channel", "Platform store", "Independent website", f"Three-month channel cost CNY {F('Options', 'H5')} against {F('Options', 'H6')}; extra setup recovered only after {F('Options', 'B8')} months"],
     ["Payment service", "Service A", "Service B", f"Saves CNY {F('Payment', 'D7')} a month; extra activation recovered in {F('Payment', 'B16')} months (trade-off: CNY {F('Payment', 'B14')} waiting for payout at peak, against {F('Payment', 'C14')})"],
     ["Logistics", "In-house warehouse + packing upgrade", "Express 3PL (Economy 3PL fails the peak)", f"CNY {F('Options', 'C11')} against {F('Options', 'C13')} a month; capacity {F('Capacity', 'B13')} against 90 needed"],
     ["Peak capacity", "Picking upgrade", "Switch to Express 3PL for month 3", f"Line capacity {F('Capacity', 'B20')} against 135 needed; peak logistics CNY {F('Options', 'F11')} against {F('Options', 'F13')}"],
     ["Tools", "Integration, security package, training", "Add barcode scanning", f"No extra capacity; cumulative setup would be CNY {F('Setup_Budget', 'B26')}, over the 18,000 budget"],
     ["Replenishment", f"Order {F('Stock', 'B21')} items (peak {F('Stock', 'B24')}) at a reorder point of 4 days' demand", "Order only the 55-item gap", f"0 unmet demand with at least {F('Stock', 'B36')} items left, against no buffer"],
     ["Overall plan", "Plan A", "Plan B", f"Lower fixed and variable cost (CNY {F('Plan_Comparison', 'B23')} against {F('Plan_Comparison', 'C23')} a month; {F('Plan_Comparison', 'B24')} against {F('Plan_Comparison', 'C24')} per order); surplus CNY {F('Plan_Comparison', 'B20')} a month higher"]], cls="small")

T["TABLE_CRITERIA"] = table(
    "Table E1. Where each assessment criterion is answered",
    ["Criterion (marks)", "What it asks for", "Where it is answered"],
    [["Business scope and model (10)", "Customers and value; roles, revenue and costs; justified channel choice", "Section 1 with Figure 2; Section 2 with Figures 3&ndash;4; Table 11"],
     ["Transaction flow and technology (15)", "Complete flow; record links; checkpoints; exception paths; responsibilities", "Section 3: Figures 5&ndash;6, Tables 1&ndash;2; integration choice"],
     ["Payment and refunds (15)", "Payment states; fee comparison; dispatch, refund and reconciliation rules", "Section 4: Figures 7&ndash;8; Section 9: Table 10; Table A8"],
     ["Inventory, logistics and calculations (20)", "Stock, bottleneck and cost calculations; capacity and service met", "Section 5: Table 3, Figure 9; Section 8: Figures 14&ndash;16, Tables 8&ndash;9; Appendix A"],
     ["Security controls and responsibility (15)", "Specific risks, controls, who carries them out, limitations", "Section 6: Table 4, Figure 10"],
     ["Overall decisions and scenarios (15)", "Fair comparison; consistent budgets; scenario responses; implementation", "Section 7: Tables 5&ndash;7, Figures 11&ndash;13; Sections 8&ndash;9; Table 11; Appendix D"],
     ["Evidence, referencing and communication (10)", "Traceable sources; facts kept apart from assumptions; clear figures and tables", "References; Appendix B (evidence); Appendix C (assumptions)"]], cls="small")

# ------------------------------------------------------------ references, evidence, assumptions
ACC = "Accessed: 14 December 2026"
refs = [
    ("Beijing Municipal People's Government", "2023", "<i>What is the 7-day unconditional return policy?</i> Consuming in Beijing FAQ. Available at: https://english.beijing.gov.cn/consuminginbeijing/faq/202306/t20230630_3151226.html"),
    ("China Daily", "2021", "&lsquo;Culture Insider: Shangsi Festival&rsquo;, <i>China Daily</i>, 14 April. Available at: https://www.chinadaily.com.cn/a/202104/14/WS607624cca31024ad0bab54dd.html"),
    ("Hong Kong Observatory", "n.d.", "<i>Gregorian&ndash;lunar calendar conversion table of 2027</i>. Available at: https://www.hko.gov.hk/en/gts/time/calendar/text/files/T2027e.txt"),
    ("JD Logistics", "n.d.", "<i>寄快递 [Send a parcel]</i>. JD Logistics official website. Available at: https://www.jdl.com/express/"),
    ("Jianxi Hanfu", "2025", "<i>How to use a Chinese hairpin? Secure your bun in 3 steps</i>. Jianxi Hanfu blog, 25 July. Available at: https://jianxihanfu.com/blogs/daily-hanfu/how-to-use-a-chinese-hairpin-secure-your-bun-in-3-steps"),
    ("Liang, L.", "2022", "&lsquo;Traditional &ldquo;hanfu&rdquo; fashion is in, but buyer beware&rsquo;, <i>Sixth Tone</i>, 20 May. Available at: https://www.sixthtone.com/news/1010374"),
    ("Luo, W.", "2025", "&lsquo;China&rsquo;s courier sector posts record-breaking growth during &ldquo;Double 11&rdquo; shopping festival&rsquo;, <i>China Daily</i>, 12 November. Available at: https://www.chinadaily.com.cn/a/202511/12/WS69146e35a310d6866eb2928d.html"),
    ("National Cyber Security Centre (NCSC)", "2026", "<i>Backing up your data</i>. Small organisations guide to cyber security. Available at: https://www.ncsc.gov.uk/collection/small-organisations-guide-to-cyber-security/backing-up-your-data"),
    ("National Institute of Standards and Technology (NIST)", "2025", "<i>NIST Special Publication 800-63B: Digital identity guidelines &ndash; authentication and authenticator management</i>. Available at: https://pages.nist.gov/800-63-4/sp800-63b.html"),
    ("OWASP", "n.d.", "<i>Transport Layer Security cheat sheet</i>. OWASP Cheat Sheet Series. Available at: https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html"),
    ("Stripe", "n.d.", "<i>Idempotent requests</i>. Stripe API reference. Available at: https://docs.stripe.com/api/idempotent_requests"),
    ("Taobao", "2025", "<i>淘宝平台服务协议 [Taobao platform service agreement]</i>. Effective 2 September 2025. Available at: https://terms.alicdn.com/legal-agreement/terms/TD/TD201609301342_19559.html"),
    ("WeChat Pay", "2024", "<i>支付成功回调通知 [Payment success notification] &ndash; JSAPI payment</i>. WeChat Pay merchant documentation centre, updated 27 December 2024. Available at: https://pay.weixin.qq.com/doc/v3/merchant/4012791861"),
    ("Zheng, Y.", "2021", "&lsquo;Millennia-old clothing back in vogue&rsquo;, <i>China Daily</i>, 1 June. Available at: https://www.chinadaily.com.cn/a/202106/01/WS60b598e5a31024ad0bac2c1a.html"),
    ("Zhu, W.", "2024", "&lsquo;Young buyers snap up snazzy traditional outfits&rsquo;, <i>China Daily</i>, 19 March. Available at: https://www.chinadaily.com.cn/a/202403/19/WS65f8ef35a31082fc043bd6cb.html"),
]
NEW = {"JD Logistics", "Taobao", "WeChat Pay"}  # accessed 15 December
NEW16 = {"China Daily", "Hong Kong Observatory"}  # accessed 16 December
T["REFERENCES"] = '<ul class="refs">' + "".join(f"<li>{a} ({y}) {t} ({'Accessed: 16 December 2026' if a in NEW16 else 'Accessed: 15 December 2026' if a in NEW else ACC}).</li>" for a, y, t in refs) + "</ul>"

T["TABLE_EVIDENCE"] = table(
    "Table B1. Evidence table: what each source supports and what it cannot establish",
    ["Source", "Type", "Information need", "Judgment it supports", "What it cannot establish"],
    [["Zheng (2021)", "News report of Yicai/Tmall and Taobao data", "Customers", "Customers are mainly young women; CNY 100&ndash;300 is the main price band, consistent with CNY 120", "Current (2026) shares; demand for hairpins specifically"],
     ["Zhu (2024)", "News report of Taobao data", "Channel", "Hanfu buyers already shop on Taobao (platform channel choice)", "That a platform store brings more orders (not assumed)"],
     ["Liang (2022)", "Journalism", "Product and supply", "Supply from small family workshops; artisan pins around CNY 100; pairing pins with dynasty styles", "Real lead times, batch capacity or defect rates"],
     ["Jianxi Hanfu (2025)", "Hanfu retailer's own guide (primary, business)", "Customer need; product features", "Secure hold matters; 10&ndash;15 cm textured shafts hold better than short or polished ones", "How many Zanhua buyers rank hold first; the retailer also sells pins, so it is not neutral"],
     ["Beijing Municipal People's Government (2023)", "Official government page (primary)", "Operating rules", "7-day no-reason return rule, return freight, refund within 7 days", "Platform-specific return procedures"],
     ["WeChat Pay (2024)", "Payment provider technical document (primary); screenshot in Figure 8", "Service functions", "Notifications must be signature-verified, are resent up to 15 times and can arrive twice; merchants must also query the order, so a notification cannot release goods alone", "How Service A or B in the case behaves; the case providers are fictional"],
     ["Stripe (n.d.)", "Payment provider technical document (primary)", "Service functions", "Idempotency keys stop a retried payment request from running twice", "That the case providers or platform support idempotency keys"],
     ["Taobao (2025)", "Platform service agreement (primary, platform)", "Limitations", "The platform can instruct Alipay to stop a seller's collections or freeze funds when the seller breaches the agreement in specified cases (such as fraud or counterfeit sales, or a risk to other users' security), so payment is tied to platform rules", "Current fees, or whether a Taobao store could use Service A or B"],
     ["JD Logistics (n.d.)", "Logistics provider service page (primary)", "Service functions", "Carriers collect from the sender (pickup in as little as one hour, or at a booked time), so the dispatch scan is the hand-over point", "Delivery times or on-time rates for any route"],
     ["OWASP (n.d.)", "Technical standard (primary)", "Security", "What HTTPS/TLS protects and does not protect", "That a given platform is configured correctly"],
     ["NIST (2025)", "Official technical standard (primary)", "Security", "Offering multi-factor authentication for staff accounts", "That MFA prevents insider misuse or reduces risk by any percentage"],
     ["NCSC (2026)", "Official government guidance (primary)", "Recovery", "Separate, unconnected backups and restore testing", "Recovery time for this business's systems"],
     ["China Daily (2021)", "News report", "Operating rules (timing)", "China Huafu Day was set in 2018 on the third day of the third lunar month, so the peak event date is fixed in advance", "That demand for Zanhua's pins peaks before this day (case peak volume used)"],
     ["Hong Kong Observatory (n.d.)", "Official calendar table (primary, government)", "Operating rules (timing)", "The third day of the third lunar month in 2027 is Friday 9 April; 5 April is Qingming", "Mainland working-day arrangements for 2027"],
     ["Luo (2025)", "News report of State Post Bureau data", "Limitations", "National parcel volume peaks strain delivery around sales events", "Any on-time rate for the chosen carrier"]], cls="small")

T["TABLE_ASSUMPTIONS"] = (
    '<p class="small">Three kinds of information are used. <b>Teaching data</b>: every price, fee, volume, capacity and lead time from Appendices 1&ndash;2, held in the Inputs sheet and never changed. <b>Verified real information</b>: the sources in Appendix B, used only for customer needs, product features, operating rules and limitations. <b>Own assumptions</b>: listed below. None changes the case data, and each states how it would be tested.</p>' +
    table("Table C1. Assumptions register",
          ["ID", "Assumption", "Why it is needed", "How it will be tested or confirmed"],
          [["A1", "An unpaid order's reservation is released after 30 minutes", "Stops abandoned orders from holding stock", "Monitor reserved-but-unpaid units daily"],
           ["A2", "Picking upgrade installed on days 19&ndash;20 of month 2; its monthly fee charged from month 3", "Timing of the peak change and the month 3 cost", "Confirm installation and billing terms with the warehouse quotation"],
           ["A3", "Reorder point = (3-day lead time + 1 safety day) &times; daily demand; order quantity = 5 days of demand", "Replenishment quantity and timing", "Day-by-day simulation (Appendix A6); review after month 1"],
           ["A4", "The integration exception list is reviewed at least every two hours during working time", "Catches duplicate captures before the daily reconciliation", "Logged review times"],
           ["A5", "Workshops can supply 450&ndash;675 items within the case lead time", "Case lead time is used; real handmade lead time may be longer (limitation)", "Written supply confirmation in month 2"],
           ["A6", "Printed SKU bin labels and pick lists use existing office equipment at no extra cost", "Supports CP2 without barcode scanning", "If not available, obtain and budget a quotation"],
           ["A7", "Damage claims are made within 48 hours of delivery, with photos", "Separates transit damage from later damage", "Track claim timing and outcomes"],
           ["A8", "Event buyers are advised to order 5 working days ahead (7 in the peak month)", "Links the service promise to the quoted 1&ndash;3 days; not an on-time rate", "Measure dispatch-to-delivery times from tracking data"],
           ["A9", "Under Plan B, the 3PL would follow Zanhua's protective packing specification within its fee", "Makes Plan B workable for fragile items", "Would need written confirmation from the 3PL"],
           ["A10", "Product specification: lightly textured 10&ndash;15 cm shafts, named dynasty styles, rigid boxes for hanging ornaments", "Turns sourced customer needs into product features", "Review comments and return reasons by SKU"],
           ["A11", "The platform allows staff sub-accounts with role permissions and order exports for the integration", "Account control and integration", "Confirm in the platform's seller documentation before launch"],
           ["A12", "The three core staff are the owner-manager, the order desk officer and the finance and admin officer; the warehouse supervisor and packers are inside the in-house quotation", "Assigning responsibilities without assuming unlimited free staff", "Roster check against the warehouse quotation"],
           ["A13", "The peak month is the 20 working days from Fri 12 March to Fri 9 April 2027 (China Huafu Day), with Mon 5 April (Qingming) as a non-working day", "Gives real dates for the advance order and order-by advice", "Check the State Council's 2027 holiday schedule and adjust dates if it differs"],
           ["A14", "A temporary packing labour arrangement can be quoted in month 2 and used in the peak month if packing falls behind two days running", "Packing runs at 96.4% of capacity at peak, so one absence would break the delivery promise", "Obtain a written quotation in month 2; its cost is not in the current figures and would be added to the peak-month costs if used"]], cls="small"))

# ------------------------------------------------------------ appendix tables
APP = []


def app_table(title, sheet, r1, r2, cols, headers):
    APP.append(table(title, headers, sheet_rows(sheet, r1, r2, cols), cls="small"))


APP.append(table("Table A1. Teaching data used (Inputs sheet; teaching data unless marked as own assumption)",
                 ["Key", "Item", "Value", "Unit", "Source"],
                 [r for r in sheet_rows("Inputs", 5, wb["Inputs"].max_row, ["A", "B", "C", "D", "E"]) if r[2] != ""], cls="small"))
app_table("Table A2. Setup investment against the CNY 18,000 budget (Setup_Budget sheet)", "Setup_Budget", 5, 18, ["A", "B", "C", "D", "E"], ["Item", "Plan A", "Plan B", "Source", "Timing"])
app_table("Table A2b. Rejected alternatives and switch condition (Setup_Budget sheet)", "Setup_Budget", 21, 26, ["A", "B", "C", "D"], ["Item", "Value", "Unit", "Formula"])
app_table("Table A3. Monthly costs and operating surplus under the case assumptions (Monthly_Surplus sheet)", "Monthly_Surplus", 6, 27, ["A", "B", "C", "D", "E"], ["Line (CNY per month)", "Plan A normal", "Plan A peak", "Plan B normal", "Formula"])
app_table("Table A4. Three-month totals: Case 1, three normal months (Three_Month sheet)", "Three_Month", 5, 10, ["A", "B", "C", "D"], ["Line", "Plan A", "Plan B", "Formula"])
app_table("Table A4b. Three-month totals: Case 2, two normal months and one peak month, Plan A (Three_Month sheet)", "Three_Month", 13, 22, ["A", "B", "D"], ["Line", "Plan A", "Formula"])
app_table("Table A5. Capacity check, normal and peak (Capacity sheet)", "Capacity", 5, 35, ["A", "B", "C", "D"], ["Item", "Value", "Unit", "Formula / note"])
app_table("Table A6. Stock, demand before replenishment and shortage (Stock sheet)", "Stock", 5, 49, ["A", "B", "C", "D"], ["Item", "Value", "Unit", "Formula / note"])
sim_h = ["Day", "Received", "Opening", "On order", "Order placed", "Demand", "Shipped", "Unmet", "Closing"]
app_table("Table A6b. Sim 1: normal month, day by day (Stock sheet F5:N26)", "Stock", 6, 26, list("FGHIJKLMN"), sim_h)
app_table("Table A6c. Sim 2: peak month with no advance order (Stock sheet F29:N50)", "Stock", 30, 50, list("FGHIJKLMN"), sim_h)
app_table("Table A6d. Sim 3: peak month with the 675-item advance order (Stock sheet F53:N74)", "Stock", 54, 74, list("FGHIJKLMN"), sim_h)
app_table("Table A7. Channel options (Options sheet)", "Options", 5, 8, ["A", "B", "C", "D", "E", "F", "H"], ["Channel", "Setup", "Platform sales normal", "Channel fees normal", "Platform sales peak", "Channel fees peak", "Setup + 3 months"])
APP.append(table("Table A8. Payment service comparison (Payment sheet)", ["Measure", "Service A", "Service B", "B &minus; A", "Unit", "Formula"],
                 sheet_rows("Payment", 5, 14, ["A", "B", "C", "D", "E", "F"]) +
                 [[fmt("Payment", "A16"), fmt("Payment", "B16"), "", "", fmt("Payment", "E16"), fmt("Payment", "F16")]], cls="small"))
app_table("Table A9. Cost structure: fixed cost per month and variable cost per order (Plan_Comparison sheet)", "Plan_Comparison", 23, 31, ["A", "B", "C", "D"], ["Item", "Plan A", "Plan B", "Unit"])
app_table("Table A10. Additional funding beyond the setup budget (Funding sheet)", "Funding", 5, 8, ["A", "B", "C", "D", "E"], ["Item", "Plan A", "Plan B", "When", "Formula / note"])
T["APPENDIX_TABLES"] = "".join(APP)

# ------------------------------------------------------------ figures
T["FLOWCHART"] = open(SVG).read()
T["FIG_GLANCE"] = charts.fig_glance(g)
T["FIG_CHANNEL"] = charts.fig_channel(g)
T["FIG_LINKS"] = charts.fig_links(g)
T["FIG_PAYMENT"] = charts.fig_payment(g)
T["FIG_CAPACITY"] = charts.fig_capacity(g)
T["FIG_COSTS"] = charts.fig_costs(g)
T["FIG_BUDGET"] = charts.fig_budget(g)
T["FIG_TIMELINE"] = charts.fig_timeline(g)
T["FIG_STOCK"] = charts.fig_stock(g)
T["FIG_WATERFALL"] = charts.fig_waterfall(g)
T["FIG_INCIDENT"] = charts.fig_incident(g)
T["FIG_PROMISE"] = charts.fig_promise(g)
T["FIG_NEEDS"] = charts.fig_needs(g)
T["FIG_MODEL"] = charts.fig_model(g)
T["FIG_CONTROLS"] = charts.fig_controls(g)
T["COVER_ART"] = charts.cover_art()
T["FIG_SCREENSHOT"] = f'<img src="data:image/png;base64,{base64.b64encode(open(SHOT, "rb").read()).decode()}" alt="Screenshot of WeChat Pay documentation on payment notifications"/>'

body = open(BODY).read()
for k, v in T.items():
    body = body.replace("{{" + k + "}}", v)

# headings: ids for TOC
heads = []


def _hid(m):
    attrs, text = m.group(1), m.group(2)
    if "notoc" in attrs:
        return m.group(0)
    i = len(heads)
    heads.append(re.sub(r"<[^>]+>", "", text))
    return f'<h2 id="h{i}"{attrs}>{text}</h2>'


body = re.sub(r"<h2([^>]*)>(.*?)</h2>", _hid, body)
left = re.findall(r"\{\{\w+\}\}", body)
assert set(left) <= {"{{WORDCOUNT}}", "{{TOC}}", "{{LOF}}"}, left

# list of figures and tables (main text only)
CAPS = []
for m in re.finditer(r"<figcaption>(Figure \d+)\. (.*?)</figcaption>|<caption>(Table \d+)\. (.*?)</caption>", body):
    num, txt = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
    plain = H.unescape(re.sub(r"<[^>]+>", "", txt))
    short = re.split(r"(?<=[a-z0-9)])\. ", plain)[0].rstrip(".")
    short = re.sub(r"\s*\((?:CNY|Plan_|Options|Monthly|items|orders)[^)]*\)$", "", short)
    CAPS.append((num, short, re.sub(r"\s+", " ", f"{num}. {plain}")[:26]))


# ------------------------------------------------------------ word count
def words_in(fragment):
    fragment = re.sub(r"<(table|figure|svg)[\s\S]*?</\1>", " ", fragment)
    txt = re.sub(r"<[^>]+>", " ", fragment)
    txt = H.unescape(txt)
    return len(re.findall(r"[A-Za-z0-9一-鿿][A-Za-z0-9'’.,%/–\-×]*", txt))


sections = re.findall(r'<section class="count"[^>]*>([\s\S]*?)</section>', body)
total = sum(words_in(s) for s in sections)
print("abstract words:", words_in(sections[0]), " abstract+main words:", total)
for s in sections:
    print("   ", words_in(s), re.sub(r"<[^>]+>", "", re.search(r"<h2[^>]*>(.*?)</h2>", s).group(1)))
body = body.replace("{{WORDCOUNT}}", f"{total:,}")

# ------------------------------------------------------------ number cross-check (main text vs workbook)
main = " ".join(sections)
main = re.sub(r"<(table|figure|svg)[\s\S]*?</\1>", " ", main)
main_txt = H.unescape(re.sub(r"<[^>]+>", " ", main))
nums = set(re.findall(r"(?<![A-Za-z\-])\d[\d,]*(?:\.\d+)?", main_txt))
wbvals = set()
for (sh, ref), v in V.items():
    try:
        f = float(v)
    except Exception:
        continue
    wbvals.add(round(f, 2)); wbvals.add(round(f * 100, 1))
for row in wb["Inputs"].iter_rows(min_row=5, values_only=True):
    if isinstance(row[2], (int, float)):
        wbvals.add(round(float(row[2]), 2)); wbvals.add(round(float(row[2]) * 100, 1))
unmatched = [x for x in sorted(nums, key=lambda x: float(x.replace(",", "").rstrip(",")))
             if round(float(x.replace(",", "").rstrip(",")), 2) not in wbvals]
print("numbers in main text not found in workbook:", unmatched)

# ------------------------------------------------------------ html + pdf (two passes for contents page numbers)
CSS = open(CSSF).read()


def toc_html(pages):
    items = []
    for i, h in enumerate(heads):
        cls = "toc-sub" if h.startswith("Appendix") or h == "References" else ""
        items.append(f'<li class="{cls}"><a href="#h{i}"><span>{H.escape(h)}</span><span class="dots"></span><span class="pg">{pages[i]}</span></a></li>')
    return '<ul class="toc-list">' + "".join(items) + "</ul>"


def lof_html(cpages):
    out = []
    for kind in ("Figure", "Table"):
        out.append(f'<h3 class="lof-h">{kind}s</h3><ul class="toc-list lof">')
        for (num, short, _), pg in zip(CAPS, cpages):
            if num.startswith(kind):
                out.append(f'<li><a><span class="lof-n">{num}</span><span class="lof-t">{H.escape(short)}</span><span class="dots"></span><span class="pg">{pg}</span></a></li>')
        out.append("</ul>")
    return "".join(out)


def render(pages, cpages=None):
    doc = body.replace("{{TOC}}", toc_html(pages)).replace("{{LOF}}", lof_html(cpages or ["00"] * len(CAPS)))
    html = f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>Zanhua Studio e-commerce operating plan</title><style>{CSS}</style></head><body>{doc}</body></html>"
    open(OUT_HTML, "w").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto("file://" + OUT_HTML)
        pg.pdf(path=OUT_PDF, format="A4", print_background=True,
               margin={"top": "16mm", "bottom": "16mm", "left": "16mm", "right": "16mm"},
               display_header_footer=True,
               header_template="<div style='font-size:7px;width:100%;padding:0 16mm;color:#8a94a3;text-align:right'>Zanhua Studio &middot; E-commerce operating plan</div>",
               footer_template="<div style='font-size:8px;width:100%;text-align:center;color:#777'><span class='pageNumber'></span></div>")
        b.close()


def find_pages():
    doc = pypdfium2.PdfDocument(OUT_PDF)
    texts = [doc[i].get_textpage().get_text_range().replace("\r", "") for i in range(len(doc))]
    toc_page = next(i for i, tx in enumerate(texts) if "List of figures and tables" in tx[:400])
    res = []
    start = toc_page + 1
    for h in heads:
        key = re.sub(r"\s+", " ", h)[:28]
        pg = next((i for i in range(start, len(texts)) if key in re.sub(r"\s+", " ", texts[i])), None)
        res.append(pg + 1 if pg is not None else "?")
        if pg is not None:
            start = pg
    cres, start = [], 0
    for _, _, key in CAPS:
        pg = next((i for i in range(start, len(texts)) if key in re.sub(r"\s+", " ", texts[i])), None)
        cres.append(pg + 1 if pg is not None else "?")
        if pg is not None:
            start = pg
    return res, cres, len(texts)


render(["00"] * len(heads))
pages, cpages, npages = find_pages()
render(pages, cpages)
pages2, cpages2, npages2 = find_pages()
assert pages2 == pages and cpages2 == cpages, (pages, pages2, cpages, cpages2)
assert "?" not in cpages, list(zip([c[0] for c in CAPS], cpages))
print("contents pages:", dict(zip(heads, pages)), "total pages:", npages2)
print("pdf written", OUT_PDF)
