"""Store calculated results next to every formula in an .xlsx, so viewers that do not recalculate
(Quick Look, Preview, some versions of Numbers) show the numbers. Formulas are kept unchanged.
Usage: add_cached_values.py FILE.xlsx"""
import re, sys, zipfile, shutil, tempfile, os
from xml.sax.saxutils import escape
import formulas

path = sys.argv[1]
sol = formulas.ExcelModel().loads(path).finish().calculate()
vals = {}
for k, v in sol.items():
    m = re.match(r"'\[.*\](.*)'!([A-Z]+\d+)$", k)
    if m:
        try:
            vals[(m.group(1).upper(), m.group(2))] = v.value[0][0]
        except Exception:
            pass

zin = zipfile.ZipFile(path)
wbxml = zin.read("xl/workbook.xml").decode()
rels = zin.read("xl/_rels/workbook.xml.rels").decode()
rid_target = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="/?(?:xl/)?([^"]+)"', rels))
rid_target.update({a: b for b, a in re.findall(r'Target="/?(?:xl/)?([^"]+)"[^>]*Id="(rId\d+)"', rels)})
sheet_file = {}
for name, rid in re.findall(r'<sheet[^>]*name="([^"]+)"[^>]*r:id="(rId\d+)"', wbxml):
    sheet_file["xl/" + rid_target[rid]] = name.upper()

filled = 0


def fill(xml, sheet):
    global filled

    def rep(m):
        global filled
        attrs, f = m.group(1), m.group(2)
        ref = re.search(r'r="([A-Z]+\d+)"', attrs).group(1)
        v = vals.get((sheet, ref))
        if v is None:
            return m.group(0)
        attrs = re.sub(r'\s+t="[^"]*"', "", attrs)
        filled += 1
        if isinstance(v, bool):
            return f'<c{attrs} t="b">{f}<v>{int(v)}</v></c>'
        try:
            fv = float(v)
            if isinstance(v, str):
                raise ValueError
            sval = repr(round(fv, 10)).rstrip("0").rstrip(".") if "." in repr(round(fv, 10)) else repr(round(fv, 10))
            return f"<c{attrs}>{f}<v>{sval}</v></c>"
        except (TypeError, ValueError):
            return f'<c{attrs} t="str">{f}<v>{escape(str(v))}</v></c>'

    return re.sub(r"<c(\s[^>]*)>(<f>.*?</f>)(?:<v\s*/>|<v>.*?</v>)?</c>", rep, xml)


tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx").name
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename in sheet_file:
            data = fill(data.decode(), sheet_file[item.filename]).encode()
        elif item.filename == "xl/workbook.xml":
            x = data.decode()
            x = re.sub(r"<calcPr[^>]*/>", "", x)
            x = x.replace("</workbook>", '<calcPr calcId="191029" fullCalcOnLoad="1"/></workbook>')
            data = x.encode()
        zout.writestr(item, data)
zin.close()
shutil.move(tmp, path)
print(f"stored {filled} calculated values in {os.path.basename(path)}")
