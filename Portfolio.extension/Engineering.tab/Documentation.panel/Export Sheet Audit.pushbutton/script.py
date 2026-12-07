# -*- coding: utf-8 -*-
from System.IO import StreamWriter
from System.Text import UTF8Encoding
from pyrevit import DB, forms, revit, script


def quoted(value):
    return '"' + (value or '').replace('"', '""') + '"'


path = forms.save_file(file_ext="csv", default_name="sheet-audit")
if not path:
    script.exit()
sheets = DB.FilteredElementCollector(revit.doc).OfClass(DB.ViewSheet)
writer = StreamWriter(path, False, UTF8Encoding(True))
try:
    writer.WriteLine("number,title,issue_date,missing_fields")
    for sheet in sorted(sheets, key=lambda s: s.SheetNumber):
        if sheet.IsPlaceholder:
            continue
        param = sheet.get_Parameter(DB.BuiltInParameter.SHEET_ISSUE_DATE)
        values = [sheet.SheetNumber, sheet.Name, param.AsString() if param else ""]
        missing = [label for label, value in zip(["number", "title", "issue_date"], values)
                   if not (value or "").strip()]
        writer.WriteLine(",".join(quoted(v) for v in values + ["|".join(missing)]))
finally:
    writer.Close()
forms.alert("Sheet audit exported.")
