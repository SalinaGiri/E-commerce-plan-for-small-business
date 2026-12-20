# E-commerce Operating Plan for a Small Business

An individual E-Commerce course report that plans the first three months of online selling for a small Shanghai shop selling handmade hanfu-style hairpins and hair sticks. It moves the shop from offline-only to online. The report covers the six assignment tasks:

1. Business model and sales channels
2. Transaction flow and information links (IDs, checkpoints)
3. Payment, refund and daily reconciliation procedures
4. Inventory and fulfilment (stock available, capacity, 3PL vs in-house)
5. Security controls and responsibilities
6. Peak demand and payment incident scenarios

## Deliverables

| File | Description |
|---|---|
| `20263830043_SalinaGiri_Ecommerce_Report.pdf` | The final report |
| `20263830043_SalinaGiri_Calculations.xlsx` | The calculation workbook, with live formulas linked to an Inputs sheet |

## Repository layout

```
.
├── instructions.md                     # Assignment brief
├── Appendices.md                       # Standard transaction data and quotations
├── E-commerce operating plan ...md     # Submission checklist
├── project_idea.md                     # Business definition and planning notes
├── MY_DETAILS.txt                      # Cover-page details and AI-use statement
├── Rebuild report.command              # Double-click to rebuild everything (macOS)
└── source/
    ├── rebuild.py              # Runs the full pipeline
    ├── build_workbook.py       # Builds the .xlsx with formulas
    ├── add_cached_values.py    # Stores calculated values so viewers that don't recalculate still show numbers
    ├── verify.py               # Recalculates and checks every figure
    ├── flowchart.py            # Swimlane transaction flowchart (SVG)
    ├── charts.py               # Report charts, read from the workbook
    ├── build_report.py         # Puts the report together, counts words, renders the PDF
    ├── report_body.html        # Report text
    ├── report.css              # Report styling
    ├── shot_wechat.py          # Captures the WeChat Pay documentation screenshot
    └── *.png                   # Screenshots used as evidence figures
```

## Rebuilding the report

1. Edit your details in `MY_DETAILS.txt`.
2. Double-click `Rebuild report.command`, or run:

   ```bash
   python3 -m venv .venv
   .venv/bin/pip install openpyxl formulas playwright pypdfium2 pillow
   .venv/bin/python -m playwright install chromium
   .venv/bin/python source/rebuild.py
   ```

The pipeline builds the workbook and checks every calculation. If any check fails, it stops before writing the PDF. It then draws the flowchart and charts from the workbook and renders the PDF. The output files are named `StudentID_Name_...`, using the details in `MY_DETAILS.txt`.
