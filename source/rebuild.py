"""Rebuild the workbook and the report PDF with the details in MY_DETAILS.txt.
Run through 'Rebuild report.command' in the project folder."""
import html, os, re, subprocess, sys, tempfile

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
PY = sys.executable


def run(*args):
    r = subprocess.run([PY, *args], cwd=SRC, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-3000:], r.stderr[-3000:])
        sys.exit(f"Step failed: {os.path.basename(args[0])}")
    return r.stdout


details = {}
with open(os.path.join(ROOT, "MY_DETAILS.txt"), encoding="utf-8") as fh:
    for line in fh:
        if line.strip().startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        key, val = k.strip().lower(), v.strip()
        if val or key not in details:  # a blank duplicate line never overrides a filled one
            details[key] = val

sid = details.get("student id", "")
name = details.get("name", "")
course = details.get("course", "")
date = details.get("submission date", "")
compact_name = re.sub(r"\s+", "", name)
prefix = details.get("file name prefix", "") or (f"{sid}_{compact_name}" if sid and name else "StudentID_Name")
prefix = re.sub(r'[\\/:*?"<>|]', "", prefix)

xlsx = os.path.join(ROOT, f"{prefix}_Calculations.xlsx")
pdf = os.path.join(ROOT, f"{prefix}_Ecommerce_Report.pdf")

print("1/4 Building the workbook ...")
run("build_workbook.py", xlsx)
run("add_cached_values.py", xlsx)
print("2/4 Checking every calculation ...")
out = run("verify.py", xlsx)
if "FAILURES: 0" not in out or "EXTRA FAILURES: 0" not in out:
    print(out)
    sys.exit("Calculation check failed - the report was not rebuilt.")

print("3/4 Preparing the report text ...")
tmp = tempfile.mkdtemp()
run("flowchart.py", os.path.join(tmp, "flow.svg"))
body = open(os.path.join(SRC, "report_body.html"), encoding="utf-8").read()
for placeholder, value in [("[Student ID]", sid), ("[Name]", name), ("[Course name and code]", course), ("[Date]", date)]:
    if value:
        body = body.replace(placeholder, html.escape(value))
body = body.replace("StudentID_Name_Calculations.xlsx", os.path.basename(xlsx))
ai = details.get("ai statement", "")
if ai:
    # Placed after the conclusion; not inside a counted section, so it is excluded from the word count.
    body = body.replace("<!--AI_STATEMENT-->", '<section class="ai"><h2>Statement on the use of generative AI</h2><p>' + html.escape(ai) + "</p></section>")
open(os.path.join(tmp, "body.html"), "w", encoding="utf-8").write(body)

print("4/4 Rendering the PDF (about a minute) ...")
out = run("build_report.py", xlsx, os.path.join(tmp, "body.html"), os.path.join(tmp, "flow.svg"),
          os.path.join(tmp, "report.html"), pdf, "report.css", "shot_wechat.png")
for line in out.splitlines():
    if line.startswith(("abstract words", "numbers in main text")):
        print("   ", line)

if prefix != "StudentID_Name":
    for old in ("StudentID_Name_Calculations.xlsx", "StudentID_Name_Ecommerce_Report.pdf"):
        p = os.path.join(ROOT, old)
        if os.path.exists(p):
            os.remove(p)

print("\nDone. Files written:")
print("   ", os.path.basename(pdf))
print("   ", os.path.basename(xlsx))
