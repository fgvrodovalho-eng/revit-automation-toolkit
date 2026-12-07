# Revit Automation Toolkit

Two independent pyRevit commands for electrical documentation. The commands operate on the active model. No external models or parameter definitions are required.

## Install in a test environment

Clone this repo, add the **parent of Portfolio.extension** to pyRevit's custom extension directories and reload pyRevit. Open a disposable project with two views on one sheet and an existing parameter filter. Look for **Engineering → Documentation**.

| Command | Operation |
| --- | --- |
| Apply View Filter | Choose sheets and one existing filter. Inspect the proposed views, then confirm one undoable transaction. Skips templates, template-controlled views, unsupported views and existing assignments. |
| Export Sheet Audit | Check sheet name, number and the optional Sheet Issue Date. Export a UTF-8 CSV with missing fields flagged; placeholder sheets are excluded. |

Filters belong to placed **views**. A view shared across sheets (such as a legend) can affect every placement. Applying a filter uses the existing definition and default graphical overrides. This prototype has been syntax-checked; in-Revit behavior still needs validation.

## Acceptance check

1. Place two distinct plan views on a test sheet. Assign the chosen filter to one in advance.
2. Preview the other view, cancel once and verify the model is unchanged.
3. Run again and confirm. Repeating the command should find no eligible views. Use Undo to restore the prior state.
4. Clear the issue date on a test sheet. Export the audit and inspect its flagged fields.
