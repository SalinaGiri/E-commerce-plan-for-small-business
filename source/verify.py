import formulas, sys, re
xl = formulas.ExcelModel().loads(sys.argv[1]).finish()
sol = xl.calculate()
vals = {}
for k, v in sol.items():
    m = re.match(r"'\[.*\](.*)'!([A-Z]+\d+)$", k)
    if m:
        try: vals[(m.group(1).upper(), m.group(2))] = v.value[0][0]
        except Exception: pass
# errors anywhere?
errs = [(k, v) for k, v in vals.items() if isinstance(v, str) and v.startswith('#')]
print("formula errors:", errs[:10])
import openpyxl
wb = openpyxl.load_workbook(sys.argv[1])
kr = wb["Key_Results"]
got = {}
for r in range(5, kr.max_row+1):
    label = kr.cell(r,2).value
    got[label] = vals.get(("KEY_RESULTS", f"C{r}"))
# independent expected values
exp = {
"Daily demand, normal":90,"Daily demand, peak":135,
"Payment fee per order, Service A":1.70,"Payment fee per order, Service B":2.16,
"Payment fees normal month, Service A":3060,"Payment fees normal month, Service B":3888,
"Monthly fee saving of A over B, normal":828,"Activation fee difference (A - B)":700,
"Months to recover A's higher activation fee":700/828,
"Cash waiting for payout, Service A, normal":32400,"Cash waiting for payout, Service B, normal":10800,
"Cash waiting for payout, Service A, peak":48600,
"Channel fees normal: platform store":7280,"Channel fees normal: independent website":6000,
"Channel fees normal: combined channels":10688,"Channel fees peak: platform store":10520,
"Logistics normal: in-house + packing upgrade":16500,"Logistics normal: Economy 3PL":15100,
"Logistics normal: Express 3PL":20800,"Logistics peak: in-house + both upgrades":22700,
"Logistics peak: Express 3PL":30700,
"In-house initial line capacity (packing bottleneck)":80,
"In-house capacity with packing upgrade (picking bottleneck)":120,
"Normal utilisation of bottleneck":0.75,"Peak shortfall without picking upgrade":15,
"In-house peak capacity with both upgrades (packing bottleneck)":140,
"Peak spare capacity after both upgrades":5,"Peak utilisation of bottleneck":135/140,
"Stock available for new orders":350,"Normal 3-day demand":270,"Normal surplus over lead time":80,
"Peak 3-day demand":405,"Peak shortage over lead time":-55,"Normal order quantity":450,
"Normal reorder point":360,"Funding per normal replenishment order":24750,
"Peak advance order quantity":675,"Peak reorder point":540,"Funding for advance peak order":37125,
"Funding for minimum 55-item gap":3025,"Lowest closing stock, peak with advance order":80,
"Plan A normal-month total costs":132640,"Plan A normal-month operating surplus":83360,
"Plan B normal-month total costs":136488,"Plan B normal-month operating surplus":79512,
"Plan A minus Plan B normal surplus":3848,"Plan A peak-month total costs":193110,
"Plan A peak-month operating surplus":130890,"Plan A peak minus normal surplus":47530,
"Plan A setup investment (normal plan)":15700,"Plan A cumulative setup incl. picking upgrade":17200,
"Plan A remaining headroom":800,"Plan B setup investment":17000,"Plan B remaining headroom":1000,
"Case 1 three-month surplus, Plan A":250080,"Case 1 three-month surplus, Plan B":238536,
"Case 1 after setup (labelled), Plan A":234380,"Case 1 after setup (labelled), Plan B":221536,
"Case 2 three-month surplus, Plan A":297610,"Case 2 cumulative setup, Plan A":17200,
"Case 2 after setup (labelled), Plan A":280410,
"Rejected switch to Express at peak: cumulative setup":17700,
"Rejected switch to Express at peak: extra monthly cost":8000,
}
bad=0
for k,e in exp.items():
    g=got.get(k)
    ok = g is not None and abs(float(g)-e)<1e-9
    if not ok: bad+=1
    print(("OK  " if ok else "FAIL"), k, g, "expected", e)
print("missing from expected:", [k for k in got if k not in exp])
print("FAILURES:", bad)
# also check sims
for cell in ["M26","N26","M50","M74","N74","J26","J74"]:
    print("Stock", cell, vals.get(("STOCK",cell)))
print("Setup within budget:", vals.get(("SETUP_BUDGET","B18")), vals.get(("SETUP_BUDGET","C18")))
print("Capacity checks:", [vals.get(("CAPACITY",c)) for c in ["B14","B17","B23","B27","B30","B31","B33","B34"]])
print("Options pass:", [vals.get(("OPTIONS",c)) for c in ["E11","H11","E12","H12","E13","H13"]])
extra = {"Website vs platform payback of extra setup":5000/1280,"Three-month channel cost: platform store":22840,
"Three-month channel cost: independent website":24000,"Three-month channel cost: combined channels":39064,
"Payment three normal months incl. activation, Service A":10380,"Payment three normal months incl. activation, Service B":12164,
"Payment fees peak month, Service A":4590,"Cash waiting for payout, Service B, peak":16200,
"In-house initial shortfall vs normal demand":10,"In-house initial: orders not processed per normal month":200,
"Peak orders not processed per month without picking upgrade":300,"Economy 3PL peak shortfall":25,
"Unmet peak demand without advance order (day 3)":55,"Waiting orders to process on peak day 4":190,"Orders still waiting after peak day 4":50,"Working days to clear the waiting backlog":11,"Peak day on which the backlog is cleared":14,"In-house setup, peak configuration":6500,"Plan A fixed costs per month (normal, excl. product)":13300,"Plan B fixed costs per month (excl. product)":13800,"Plan A variable cost per order (excl. product)":11.3,"Plan B variable cost per order (excl. product)":13.16,"Plan A fixed costs per month, peak configuration":14100,"Orders above which Plan A peak configuration is cheaper":162,"Plan A monthly capacity, normal configuration":2400,"Plan A monthly capacity, peak configuration":2800,"Plan B monthly capacity":3200,"Additional funding total, Plan A":110475,"Additional funding total, Plan B":78075,"Share of Plan A funding that is peak payout float":48600/110475,"Lowest closing stock, normal month":80,
"Replenishment ordered in normal month":1800,"Replenishment ordered during peak month (excl. advance)":2700,
"Peak revenue change vs normal":108000,"Peak product cost change":49500,"Peak commission change":3240,
"Peak payment fee change":1530,"Peak upgrade fee change":800,"Peak per-order logistics change":5400,
"Peak total cost change":60470,"Plan A normal costs excluding product":33640,"Plan B normal costs excluding product":37488,
"Plan A peak revenue":324000,"Plan A peak product cost":148500,"Normal revenue":216000,"Normal product cost":99000,
"Case 2 minus Case 1, Plan A":47530,"Upgrade then switch: cumulative setup":19200}
bad2=0
for k,e in extra.items():
    g=got.get(k); ok = g is not None and abs(float(g)-e)<1e-6
    bad2+= (not ok); print(("OK  " if ok else "FAIL"),k,g,e)
print("EXTRA FAILURES:",bad2, "missing:", [k for k in got if k not in exp and k not in extra])
