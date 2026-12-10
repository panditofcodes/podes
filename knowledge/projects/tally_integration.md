# Tally Integration

Piyush developed source-level ERPNext-to-Tally exchange workflows using XML generation, browser-side communication and import-response parsing.

## Configuration

Tally Settings, endpoint construction, connection testing, company identity validation using a company GUID, and setup-time fields for synchronization state/GUID references.

## Master data

Customer existence checks, create/update XML generation, import response parsing, GUID retrieval/storage, and stock-item/ledger validation requests.

## Transactions

The documented transaction workflows specifically include Sales Invoice and Payment Entry receipt vouchers.

Do not claim Purchase Receipt voucher generation or other voucher types unless separately established by source evidence.
Sales Invoice validation and posting with company/customer/item checks; Payment Entry receipt-voucher XML generation and posting; browser-side XML parsing, import-result validation and GUID extraction; and status/timeline messaging for supported posting paths.

The source expects a browser-side communication bridge or extension and a reachable Tally installation. Live Tally operation was not independently validated. Do not claim production synchronization or transaction volumes.
