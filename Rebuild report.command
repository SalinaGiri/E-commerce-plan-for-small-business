#!/bin/bash
# Double-click to rebuild the report PDF and workbook using MY_DETAILS.txt.
cd "$(dirname "$0")" || exit 1
VENV=".venv"
if [ ! -x "$VENV/bin/python" ] || ! "$VENV/bin/python" -c "import openpyxl, formulas, playwright, pypdfium2, PIL" 2>/dev/null; then
  echo "First run: setting up the tools (needs internet, takes a few minutes) ..."
  python3 -m venv "$VENV" || { echo "Could not create the Python environment."; read -r -p "Press Enter to close"; exit 1; }
  "$VENV/bin/pip" install -q --disable-pip-version-check openpyxl formulas playwright pypdfium2 pillow || { echo "Install failed."; read -r -p "Press Enter to close"; exit 1; }
  "$VENV/bin/python" -m playwright install chromium || { echo "Browser download failed."; read -r -p "Press Enter to close"; exit 1; }
fi
"$VENV/bin/python" source/rebuild.py
echo
read -r -p "Press Enter to close this window"
