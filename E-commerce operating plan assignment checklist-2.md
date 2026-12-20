# E-commerce operating plan assignment checklist

Dec 14, 2026 · @salina

## How to use this checklist

Tick each box as you finish it. Every item comes from the assignment brief, Appendices 1 and 2, or your lecturer's clarifications. Figures marked "derived" are simple arithmetic on the case data; all other figures are copied from the appendices.

### Core case figures

| Item | Case value |
| --- | --- |
| Selling price per order (one item per order) | CNY 120 |
| Purchase cost per item | CNY 55 |
| Orders per month | 1,800 normal; 2,700 peak |
| Working days per month | 20, demand spread evenly |
| Daily demand (derived) | 90 normal; 135 peak |
| Other fixed operating costs | CNY 6,000 per month (three core staff and routine administration) |
| One-time setup budget | CNY 18,000, cumulative across all three months |
| Accounting unit | CNY, no currency conversion |

### Sales channels (choose one)

| Channel | Setup (CNY) | Monthly fixed fee (CNY) | Commission | Order split |
| --- | --- | --- | --- | --- |
| Platform store | 1,000 | 800 | 3% of sales value | 100% platform |
| Independent website | 6,000 | 6,000 | None | 100% own website |
| Combined channels | 7,000 | 6,800 | 3% of platform sales value only | 60% platform, 40% own website |

### Payment services (choose one)

| Service | Activation (CNY) | Fee per successful capture | Payout timing | Monthly fee |
| --- | --- | --- | --- | --- |
| Service A | 1,200 | 1.0% of order value + CNY 0.50 | 3 working days after capture | None |
| Service B | 500 | 1.8% of order value | 1 working day after capture | None |

### Logistics (choose one main arrangement)

| Arrangement | Setup (CNY) | Monthly fixed fee (CNY) | Per-order fee (CNY) | Capacity | Quoted delivery time |
| --- | --- | --- | --- | --- | --- |
| In-house warehouse | 3,000 | 4,500 | 6 | Set by the stage table below | 1 to 3 working days after dispatch |
| Economy 3PL | 1,500 | 700 | 8 | Up to 110 orders per working day | 3 to 5 working days after order acceptance |
| Express 3PL | 2,000 | 1,000 | 11 | Up to 160 orders per working day | 1 to 2 working days after order acceptance |

### In-house stages and upgrades

| Stage or upgrade | Daily capacity or effect | Extra setup (CNY) | Extra monthly fee (CNY) |
| --- | --- | --- | --- |
| Initial picking | 120 orders per working day | Included | Included |
| Initial packing | 80 orders per working day | Included | Included |
| Initial dispatch | 150 orders per working day | Included | Included |
| Packing upgrade | Packing rises to 140 orders per working day | 2,000 | 1,200 |
| Picking upgrade | Picking rises to 180 orders per working day | 1,500 | 800 |

### Starting stock

| Item | Case value |
| --- | --- |
| Physical stock on hand | 450 items, the same for any logistics arrangement |
| Reserved for earlier orders | 90 items |
| Damaged and on hold | 10 other items, no overlap with reserved stock |
| Incoming stock available immediately | 0 items |
| Replenishment lead time | 3 full working days after ordering; usable before work starts on working day 4 |

### Optional tools

| Option | Setup (CNY) | Monthly fee (CNY) | What it provides |
| --- | --- | --- | --- |
| Order-inventory data integration | 4,000 | 500 | Links records, synchronises states, lists exceptions; checks and follow-up still required |
| Barcode scanning setup | 2,500 | 100 | Captures product and stock events; does not raise daily capacity |
| Account, logging and backup package | 3,000 | 300 | Multi-factor authentication, permission settings, logs, separate backup tools |
| Staff training and process drill | 1,500 | 0 | Role-based training and one exception-handling drill; the business maintains the process afterwards |

### Where the marks are

| Area | Marks |
| --- | --- |
| Inventory, logistics and calculations | 20 |
| Transaction flow and technology | 15 |
| Payment and refunds | 15 |
| Security controls and responsibility | 15 |
| Overall decisions and scenarios | 15 |
| Business scope and model | 10 |
| Evidence, referencing and communication | 10 |
| Total | 100 |

## Deliverables and submission

Submit two files by Dec 20, 2026. This is individual work.

- [ ] Report as a PDF, in English, containing the main text, references and appendices
- [ ] Report named `StudentID_Name_Ecommerce_Report.pdf`
- [ ] Calculation workbook as an XLSX file, with formulas kept so someone else can reproduce every calculation
- [ ] Workbook named `StudentID_Name_Calculations.xlsx`
- [ ] Every result in the PDF matches the same result in the workbook
- [ ] If you used generative AI: a short statement at the end naming the tool, its purpose and the checks you carried out yourself (excluded from the word limit)
- [ ] Analysis and calculations done independently; tools used only for searching, language revision or diagram creation
- [ ] You can explain your processes, data, calculations and major choices if asked

## Define the business and market

Pick a product and market first, because every task's justification depends on them.

- [ ] Choose one physical product or one clearly defined product category
- [ ] Choose one domestic market within a country or region
- [ ] Product is not food, medicine, a financial product or anything needing specialist conditions
- [ ] Business is not cross-border
- [ ] Describe your target customers and their specific needs
- [ ] Describe your product's features
- [ ] State the service you promise (for example dispatch time, delivery time, returns window)
- [ ] Keep the scope manageable for a small business; you do not need to serve every customer or product
- [ ] A fictional small business is allowed
- [ ] Use your product and market to inform decisions, but use the appendix data for all calculations
- [ ] Use real market information only to discuss limitations; never replace the common data with unexplained estimates
- [ ] Where real prices in your market differ from the case figures, discuss this as a limitation
- [ ] Leave out a full marketing campaign and a legal compliance framework (out of scope)

## Task 1: Business model and sales channel (10 marks)

- [ ] Explain what the business sells, who its customers are and what value it offers
- [ ] Describe the roles of the business, the platform, suppliers, the payment provider and the logistics provider
- [ ] Explain the revenue sources
- [ ] Explain the main costs
- [ ] Distinguish three ways of classifying the business: by trading parties, by sources of revenue and by sales channels
- [ ] Compare at least two of the three channel arrangements in Appendix 1 (platform store, independent website, combined channels)
- [ ] Choose one channel and explain the choice in relation to your customers and product
- [ ] Discuss the effect of the choice on costs
- [ ] Discuss the effect on customer access
- [ ] Discuss the effect on access to data
- [ ] Discuss the effect on everyday operations
- [ ] Do not justify the choice by platform popularity or by a website "looking more professional" alone
- [ ] Use the same total order forecast for every channel; do not assume a channel brings extra orders or a higher conversion rate
- [ ] For combined channels: 60% of orders through the platform, 40% through the website, commission on platform sales only, no double-counted orders or product costs
- [ ] Remember that payment processing fees are separate from channel fees

## Task 2: Transaction flow and information links (15 marks)

### Flowchart

- [ ] Draw a flowchart covering all nine stages: product display, ordering, payment confirmation, inventory handling, picking, dispatch, delivery, returns, refunds
- [ ] Show the main responsibilities of the customer, the business, the payment provider, the warehouse and the delivery provider (swimlanes make this clear)
- [ ] Add the Task 3 payment rules to the flowchart: dispatch release condition, refund path and daily reconciliation
- [ ] Show the exception paths, not only the normal path

### Record links

- [ ] Explain how product IDs, order IDs, payment transaction IDs and shipment tracking numbers are linked
- [ ] Identify what information must pass between each stage
- [ ] Explain how mismatches will be detected

### Checkpoints (at least two)

For each checkpoint:

- [ ] Checkpoint 1: who handles a failed check
- [ ] Checkpoint 1: which records they examine
- [ ] Checkpoint 1: which conditions must be met before the process continues
- [ ] Checkpoint 2: who handles a failed check
- [ ] Checkpoint 2: which records they examine
- [ ] Checkpoint 2: which conditions must be met before the process continues

### Technology

- [ ] Choose manual records, existing software or data integration
- [ ] Explain why that approach suits your order volume (90 orders a day normal, 135 peak, derived)
- [ ] Discuss technology only where it supports the process; no full network topology or glossary needed
- [ ] If you use the integration tool, state that checks and follow-up action are still required

## Task 3: Payment, refunds and reconciliation (15 marks)

### Choosing a service

- [ ] Compare Service A and Service B on activation fee, fee per successful capture and payout timing
- [ ] Work out the fee per order for each: A = 1.0% × 120 + 0.50; B = 1.8% × 120
- [ ] Explain how the fees affect the business (monthly cost, and activation cost against the setup budget)
- [ ] Explain how the payout delay affects the business (cash tied up before money reaches the bank)
- [ ] Treat both services as functionally equal: same payment methods, no monthly fee, same record checks
- [ ] Choose the service that fits your operating plan and say why

### Dispatch release rule

- [ ] State which payment records allow an order to be released for dispatch: successful capture, matching amount and currency, and clearance of any other holds
- [ ] State that dispatch does not wait for the payout to reach the merchant's bank account
- [ ] Name who checks the amount, the currency, the order reference and the payment status
- [ ] Never release an order based only on a customer screenshot or an unmatched notification

### Payment states

- [ ] Distinguish the customer making a payment
- [ ] Distinguish the provider confirming (capturing) the payment
- [ ] Distinguish the merchant receiving the payout

### Procedures

- [ ] Design the refund procedure (who starts it, which records are checked, how refund status is confirmed)
- [ ] Design the daily reconciliation procedure (order records against payment records against payouts)
- [ ] Add these rules to the Task 2 flowchart
- [ ] Apply these rules to the Scenario 2 duplicate payment

## Task 4: Inventory and fulfilment (20 marks)

### Choosing logistics

- [ ] Compare at least two of: in-house warehouse, Economy 3PL, Express 3PL
- [ ] Compare them on fees, capacity, delivery promises, operating responsibilities and returns
- [ ] Choose one main arrangement and explain how it fits your product and target customers
- [ ] Logistics cost = monthly fixed fee + (per-order fee × orders) + any upgrade monthly fees
- [ ] Note what each fee covers: 3PL fees include storage, picking, packing and delivery; in-house per-order fee covers packaging and delivery, its fixed fee covers the warehouse and labour
- [ ] Use one main arrangement per plan in the normal month; do not invent a combined service with no quotation

### Capacity and bottleneck

- [ ] In-house: compare picking, packing and dispatch against daily demand; the slowest stage is the bottleneck
- [ ] In-house: remember each upgrade raises only its own stage; recheck the others after any upgrade
- [ ] In-house: consider internal queues and dispatch time on top of the quoted 1 to 3 days after dispatch
- [ ] 3PL: check daily demand against the provider's overall limit (110 or 160 orders per working day); do not apply in-house station figures
- [ ] 3PL: the quoted time starts only once payment and saleable-stock conditions are met and the provider accepts the order within capacity
- [ ] Use the data to decide which capacity upgrades are needed
- [ ] Do not treat quoted capacity or delivery times as proof of actual performance
- [ ] Do not turn a quoted delivery time into an on-time rate (no historical rate is given)

### Stock

- [ ] Stock available for new orders = physical stock − reserved − damaged and on hold (450 − 90 − 10)
- [ ] Demand before replenishment arrives = daily demand × 3 working days
- [ ] Compare the two and identify any shortage
- [ ] Explain how reserved stock affects stock available for sale
- [ ] Explain how goods on hold affect it
- [ ] Explain how cancelled orders affect it (reservation released)
- [ ] Explain how returned items affect it (saleable only after inspection)
- [ ] Choose and justify a replenishment quantity
- [ ] State when replenishment must be ordered (3 full working days ahead; usable from the start of working day 4)
- [ ] State the extra product funding needed (quantity × CNY 55); this sits outside the CNY 18,000 setup budget
- [ ] Do not add stock without explanation or shorten the lead time

### Returns and indicators

- [ ] Design a returns process (no return fees in the baseline, but the process is still required)
- [ ] List the fulfilment indicators you would record and check (for example dispatch within promise, picking errors, return processing time)

## Task 5: Security controls and responsibilities (15 marks)

- [ ] Identify at least four specific risks in your own process
- [ ] Cover at least three different areas (for example staff accounts, order or payment records, warehouse data, supplier files, system recovery)
- [ ] Present them in a security risk and control table

For every risk, state all six:

- [ ] The data or business activity to protect
- [ ] How the risk could arise
- [ ] Its possible impact
- [ ] The control you would use
- [ ] Who would carry out the control
- [ ] The limitations that remain after the control

Also:

- [ ] Explain the role of HTTPS, authentication, access permissions, logs and backups where relevant (no need to describe encryption algorithms)
- [ ] Cover account management, access control and recovery arrangements even if you do not buy the security package
- [ ] If you use alternative tools or procedures, explain their costs and how they will be used
- [ ] Label any new quotation as an assumption, explain what it covers and include it in the budget
- [ ] Avoid generic phrases such as "hacker attacks", "stronger encryption" or "better security awareness"
- [ ] Do not claim percentage risk reductions or guaranteed security from any tool

## Task 6: Two plans, final choice and implementation (15 marks)

### Two candidate plans

- [ ] Plan A covers channel, payment, logistics, necessary technology and security
- [ ] Plan B covers channel, payment, logistics, necessary technology and security
- [ ] The plans differ in at least two major decisions
- [ ] Both plans fit your stated customers and service promises
- [ ] Neither plan is obviously unworkable just to make the other look better
- [ ] Each plan's setup investment stays within CNY 18,000

### Fair comparison (same basis for both)

- [ ] Setup investment
- [ ] Normal-month costs
- [ ] Normal-month operating surplus under the case assumptions
- [ ] Capacity
- [ ] Service trade-offs
- [ ] Present this as a comparison of the two plans (a required component)

### Selection and implementation

- [ ] Select one plan and explain why
- [ ] Identify the three highest-priority actions
- [ ] Name the responsible role for each action
- [ ] Set out the implementation sequence over the first three months (the three-month implementation plan, a required component)
- [ ] Define at least three performance indicators
- [ ] State one condition that could change your choice

### Scenarios

- [ ] Analyse Scenario 1 and Scenario 2 (next two sections)
- [ ] If a scenario makes you change an initial choice, explain the reasons, costs and business effects

## Scenario 1: Peak-month growth

Orders rise from 1,800 to 2,700 with 20 working days unchanged (135 orders a day, derived). The peak is known before the sales event begins.

- [ ] Recalculate monthly costs for your chosen plan
- [ ] Recalculate capacity requirements against 135 orders a day
- [ ] Test the peak using the same stock snapshot (stock available for new orders against 3 working days of peak demand) and identify any gap
- [ ] Explain the advance stock preparation, or the changes to promises, needed before the sales event
- [ ] State when advance replenishment must be ordered and the extra product funding required
- [ ] Say whether the original plan can keep its delivery promise
- [ ] Say what should change
- [ ] Say what limits remain
- [ ] Calculate peak-month costs and operating surplus for the chosen or revised plan
- [ ] Explain each change from the normal month (variable costs scale with orders; fixed fees change only with an upgrade or switch)

Rules for this scenario:

- [ ] You may plan replenishment in advance, but do not shorten the 3-working-day lead time
- [ ] Do not increase capacity without a specified upgrade
- [ ] If you switch logistics arrangement, add the new one-time fee; earlier investments are not refunded
- [ ] Keep cumulative setup investment within CNY 18,000
- [ ] For any proposal outside the given arrangements, state its conditions, note that it needs a further quotation, and do not present it as a proven baseline

## Scenario 2: Duplicate payment

| Time | Event |
| --- | --- |
| 10:01 | Provider records P-01 as successfully captured for CNY 120 against order R-601 |
| After 10:01 | Order system still shows "Awaiting payment"; customer sees "Payment not yet confirmed" and pays again |
| 10:04 | Provider records P-02 as successfully captured for CNY 120 against the same order |
| Now | Goods not dispatched; order and payment records not reconciled; no refund recorded |

- [ ] State which records to verify first
- [ ] Explain how to handle the order (R-601 is one order, not two)
- [ ] Explain how to handle the duplicate payment
- [ ] Explain how to handle the inventory
- [ ] Explain how and what to tell the customer
- [ ] Identify the possible points where the information flow failed
- [ ] Specify the checks needed to prevent a repeat
- [ ] List the records that should remain after the incident for reconciliation and tracking
- [ ] Apply the Task 3 dispatch, refund and reconciliation rules
- [ ] Never treat two successful captures as two valid orders
- [ ] Keep this incident out of the normal-month and peak-month baseline figures

## Required calculations and workbook

### The four required groups

- [ ] Group 1: normal-month costs, operating surplus under the case assumptions and setup budget use, for both candidate plans
- [ ] Group 2: capacity check for the chosen logistics arrangement, normal month and a new check for the peak month
- [ ] Group 3: stock available for new orders, demand before replenishment arrives, and any shortage
- [ ] Group 4: peak-month costs and operating surplus for the chosen or revised plan, with an explanation of the changes from the normal month

### Operating surplus rules (Appendix 1)

Monthly operating surplus = sales revenue − product purchase costs − channel fees − payment processing fees − logistics costs − monthly fees for selected tools − other fixed operating costs (CNY 6,000)

- [ ] Use exactly this formula
- [ ] Assume every forecast order is eventually completed, with one successful capture per order
- [ ] Exclude extra refunds, loss, damage and bad debt from the baseline
- [ ] List one-time investment separately; do not deduct it from the monthly surplus
- [ ] Call it "operating surplus under the case assumptions", never "net profit" (tax and depreciation are excluded)
- [ ] Case 1, three normal months: show the three-month operating surplus and the one-time setup investment for both candidate plans
- [ ] Case 2, two normal months followed by one peak month: calculate for your final chosen plan only, including any changes needed for the peak month and their additional costs
- [ ] Keep one-time investment separate from operating surplus; you may also show the result after deducting the investment, but only if it is clearly labelled
- [ ] No peak-month calculation is needed for the other candidate plan (lecturer's clarification)
- [ ] No other financial appraisal methods needed

### Setup budget rules

- [ ] Setup budget covers only one-time configuration, service activation and logistics setup costs (channel setup, payment activation, logistics setup, upgrades, tool setup)
- [ ] Product purchases, money tied up in stock and monthly operating costs are funded separately and do not use the CNY 18,000
- [ ] Identify any additional funding needed (for example advance stock, cash waiting for payouts); a full cash-flow statement is not required
- [ ] Warehouse labour, including upgrade labour, is already inside the logistics quotations; do not assume unlimited free staff

### Presentation rules (lecturer's clarification)

- [ ] Every calculation shows its data source, units, formula and result
- [ ] Main text: key formulas, results and a short explanation of what each result means for your decisions
- [ ] PDF appendices: the detailed calculation tables
- [ ] Workbook: the same calculations as working formulas
- [ ] PDF and workbook results match exactly, with the same rounding
- [ ] No need to repeat every step in the main text
- [ ] Where a plan fails a requirement, name the gap and propose a response with clear conditions
- [ ] Remember: lower cost does not prove enough capacity, and a demand forecast does not prove a delivery promise can be met
- [ ] The full-month model and the stock timing check are separate analyses; one cannot replace the other

### Suggested workbook sheets

1. Inputs: every appendix figure in its own cell with source and unit; all other sheets refer to these cells
2. Setup budget: both plans, including any peak-month changes
3. Monthly surplus: both plans, normal and peak
4. Three-month totals: case 1 for both plans; case 2 for the chosen plan only, with peak changes and their costs
5. Capacity: stage-by-stage or 3PL-limit checks, normal and peak
6. Stock: available stock, 3-day demand, gap, replenishment quantity, order timing, funding
7. Payment comparison: per-order fee, monthly fee, activation fee, payout delay
8. Key results: every number the main text cites, for a final PDF cross-check

## Sources, evidence and referencing (10 marks)

### Sources

- [ ] At least eight traceable external sources (the brief, the appendices and your own assumptions do not count)
- [ ] At least four of them are official pages, technical documents or other primary sources from businesses, platforms, payment providers or logistics providers
- [ ] Sources serve different information needs (customer needs, product features, service functions, operating rules, limitations of your plan)
- [ ] Repeated screenshots from the same source count as one source
- [ ] No invented sources, citations or business facts

### Citing

- [ ] Cite a source wherever it supports a statement in the text
- [ ] Use one consistent author-date referencing style throughout
- [ ] Web sources include the publishing organisation, title, URL and access date
- [ ] Screenshots used only where useful, each with its source identified (marks are not based on screenshot count)

### Evidence table (required component)

- [ ] For each source: the judgment it supports
- [ ] For each source: what it cannot establish

### Three kinds of information, kept separate

- [ ] Teaching data from the appendices
- [ ] Real information you have verified
- [ ] Your own assumptions, clearly labelled, never overriding the common case conditions
- [ ] Any benefit you claim for a tool beyond the appendix description is labelled as an assumption to be tested, with how you would test it

## Report structure and word count

### Report parts, in order

- [ ] Cover page
- [ ] Abstract of about 150 words
- [ ] Main analysis addressing all six tasks, organised around your operating plan (related sections may be combined, but every task must be clearly addressed)
- [ ] Key conclusions and reasons in the main text, not only in the appendices
- [ ] References
- [ ] Appendices (detailed calculation tables and any other supporting material)
- [ ] AI statement at the end, if generative AI was used

### Required components (main text or appendices)

- [ ] Transaction flowchart
- [ ] Comparison of the two plans
- [ ] Cost and capacity calculations
- [ ] Security risk and control table
- [ ] Three-month implementation plan
- [ ] Evidence table

### Word count: 3,000 to 3,500 words

| Counts toward the limit | Does not count |
| --- | --- |
| Abstract | Cover page |
| Main written discussion | Tables, figures and flowcharts, including their titles, labels and captions |
|  | Reference list |
|  | Appendices |
|  | AI statement |

- [ ] Main text plus abstract is between 3,000 and 3,500 words
- [ ] Tables and captions kept concise
- [ ] Substantial explanations and arguments kept in the written discussion, not inside tables or captions
- [ ] Clear English with accurate use of terms; plain wording over elaborate wording

## Rules not to break

These case rules are scattered across the brief and appendices; breaking any one costs marks.

- Do not let any channel generate extra orders or a higher conversion rate
- Do not double-count orders or product costs for combined channels
- Do not change, override or replace the appendix prices, capacities, rates, order volumes or lead times
- Do not shorten the replenishment lead time or add stock without explanation
- Do not raise capacity without a specified upgrade; barcode scanning and other tools add no capacity
- Do not apply in-house station figures to a 3PL
- Do not invent a combined logistics service with no quotation
- Do not treat a quoted delivery time as an on-time rate or as proof of performance
- Do not release an order on a customer screenshot or an unmatched notification
- Do not make dispatch wait for the payout; do not treat a payout as the same thing as a capture
- Do not treat two successful captures as two valid orders
- Do not include Scenario 2 in the monthly baseline
- Do not deduct one-time investment from the monthly surplus, or call the surplus net profit
- Do not exceed CNY 18,000 cumulative setup investment, including any peak-month switch (earlier fees are not refunded)
- Do not claim extra order growth, capacity gains or percentage risk reductions from any tool
- Do not build an obviously unworkable second plan
- Do not use general phrases ("optimise logistics", "improve security") in place of analysis
- Do not choose food, medicine, financial products, specialist goods or a cross-border model
- Do not invent sources, citations or business facts

## Final checks before submitting

- [ ] All six tasks clearly addressed, plus both scenarios
- [ ] Product, market, customers, needs, features and service promise stated near the start
- [ ] Abstract plus main text between 3,000 and 3,500 words
- [ ] All six required components present: flowchart, plan comparison, cost and capacity calculations, security table, three-month plan, evidence table
- [ ] All four calculation groups present, plus case 1 (both plans) and case 2 (chosen plan, with peak changes and their costs)
- [ ] Every number in the PDF checked against the workbook's key results sheet
- [ ] Workbook formulas still live (not pasted as values)
- [ ] Units (CNY, orders per working day, items, working days) labelled on every table
- [ ] Cumulative setup investment of each plan, including peak changes, at or below CNY 18,000
- [ ] Teaching data, verified real information and assumptions clearly distinguished
- [ ] At least eight external sources, at least four primary, all cited in author-date style with organisation, title, URL and access date
- [ ] Cover page, references and appendices inside the PDF
- [ ] AI statement added if generative AI was used
- [ ] Both files named correctly and submitted by 20 December 2026
