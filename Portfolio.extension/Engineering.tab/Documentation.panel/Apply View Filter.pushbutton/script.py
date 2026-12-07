# -*- coding: utf-8 -*-
from pyrevit import DB, forms, revit, script

doc = revit.doc
sheets = forms.select_sheets(title="Choose sheets", multiple=True)
if not sheets:
    script.exit()

filters = {f.Name: f for f in DB.FilteredElementCollector(doc)
           .OfClass(DB.ParameterFilterElement)}
if not filters:
    forms.alert("Create a parameter filter in the project first.", exitscript=True)
name = forms.SelectFromList.show(sorted(filters), title="Choose a parameter filter")
if not name:
    script.exit()
filter_id = filters[name].Id
targets = []
seen = set()
for sheet in sheets:
    for view_id in sheet.GetAllPlacedViews():
        if view_id in seen:
            continue
        seen.add(view_id)
        view = doc.GetElement(view_id)
        if view.IsTemplate or view.ViewTemplateId != DB.ElementId.InvalidElementId:
            continue
        if view.AreGraphicsOverridesAllowed() and filter_id not in list(view.GetFilters()):
            targets.append(view)

if not targets:
    forms.alert("No eligible views require this filter.", exitscript=True)
preview = "\n".join(sorted(view.Name for view in targets))
if forms.alert("Apply {0} to these views?\n\n{1}".format(name, preview),
               yes=True, no=True):
    with revit.Transaction("Apply filter to placed views"):
        for view in targets:
            view.AddFilter(filter_id)
