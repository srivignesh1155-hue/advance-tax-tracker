"""Sample workbooks for Import from Excel. Passwords are never written into a download."""
import io

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

import clients

COLUMNS = [("Name", 34), ("PAN", 16), ("Password", 22), ("AISP", 22)]
HELP = [
    ("Name", "Client's name. For a client already in the master, leave blank to keep the saved name."),
    ("PAN", "Required. Like ABCDE1234F. This is what matches a row to a client."),
    ("Password", "Income Tax portal password. Required for a new client; blank keeps the saved one."),
    ("AISP", "Optional. Password that opens the AIS / TIS PDFs; blank keeps the saved one."),
    ("", ""),
    ("Example", "Name: Sample Client | PAN: ABCDE1234F | Password: the portal password"),
    ("Note", "Fill the first sheet only, keep its headings, then use Import from Excel."),
    ("Note", "Clients you removed are not added back by an import. Use + Add client for those."),
]


def _workbook(rows):
    wb = Workbook()
    ws = wb.active
    ws.title = "Clients"
    for col, (title, width) in enumerate(COLUMNS, 1):
        cell = ws.cell(1, col, title)
        cell.font, cell.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="111111")
        ws.column_dimensions[cell.column_letter].width = width
    for r, row in enumerate(rows, 2):
        for col, value in enumerate(row, 1):
            cell = ws.cell(r, col, value)
            cell.data_type = "s"  # a name must never run as a formula
    for col in (3, 4):  # keep passwords such as 0012 exactly as typed
        for r in range(2, max(len(rows), 200) + 2):
            ws.cell(r, col).number_format = "@"
    ws.freeze_panes = "A2"
    help_sheet = wb.create_sheet("How to fill")
    help_sheet.column_dimensions["A"].width, help_sheet.column_dimensions["B"].width = 12, 90
    for r, (a, b) in enumerate(HELP, 1):
        help_sheet.cell(r, 1, a).font = Font(bold=True)
        help_sheet.cell(r, 2, b).alignment = Alignment(wrap_text=True, vertical="top")
    out = io.BytesIO()
    wb.save(out)
    return out.getvalue()


def blank():
    return _workbook([])


def current():
    """Every client's name and PAN, to edit and import back."""
    people = sorted(clients.load().items(), key=lambda kv: kv[1]["name"].lower())
    return _workbook([(c["name"], pan) for pan, c in people])


FILES = {"/download/client-sample.xlsx": ("Client_import_sample.xlsx", blank),
         "/download/client-list.xlsx": ("Client_list_for_update.xlsx", current)}
