# Form Layout Manager

Piyush worked on a Form Layout Manager feature intended to export DocType form-layout customization from ERPNext's Customize Form workflow.

## Intended workflow
1. Open Customize Form and select a DocType.
2. Customize the form layout.
3. Use an Export Layout action.
4. Select the target app.
5. Generate a DocType-based JSON file under a `layouts/` directory, for example `sales_order.json`.

## Design details
- Export layout customization without saving Customize Form as part of the export action.
- Compare DocType metadata with original database metadata to identify custom fields.
- Use an app-specific field naming convention.
- JavaScript entry points discussed include `setup(frm)` and `open_export_dialog(frm)`.
- Server-side whitelisted methods locate the target app and support export.

Final deployment and production verification are not established. Do not claim universal availability in every environment.
