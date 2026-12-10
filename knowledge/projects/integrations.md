# ERP and External-System Integrations

## Tally
Source includes Tally Settings, endpoint connection testing, company GUID validation, customer existence checks, create/update XML generation, import-response parsing, GUID storage, stock-item/ledger validation, Sales Invoice validation/posting and Payment Entry receipt-voucher XML workflows. A browser-side communication bridge/extension and reachable Tally instance are expected. Live end-to-end operation was not tested.

## GST lookup
GSTIN validation and external lookup request paths exist. Some GST-based Customer/Supplier creation modules contain Python syntax errors and are not verified executable. External service behavior was not tested.

## NIC e-invoice and E-Way Bill
Methods to retrieve submitted-invoice PDF output using IRN and E-Way Bill detailed-print PDF output are present in a Sales Invoice API module with a Python syntax error. Partially verified only.

## PDF signing
Source includes API and FTPS signing paths, PDF generation from configured Print Formats, signing on configured Sales Invoice submission, optional email delivery, signing logs and signed PDF download. External signing endpoints were not tested. An empty/invalid JSON artifact exists in the supplied signing archive.

## Local DSC / PKCS#11
A separate FastAPI service contains health, certificate-discovery and PDF-signing routes, PKCS#11 token/library access, certificate enumeration/selection, pyHanko signing and structured errors. Live token/driver/certificate testing and end-to-end ERPNext connectivity were not verified.

## Attendance devices
Device-format processors support device-export processing, not a verified live biometric terminal connection.
