# Scan Audit and Company Scope

Every completed StockGuard scan creates a stockguard.scan.run record containing its parameters, initiating user, company, start and finish timestamps, duration, and number of alerts created.

Alerts created during a scan link back to that run. Open a scan-history record and use **View Generated Alerts** to inspect the records produced by that execution.

## Company isolation

A scan evaluates completed stock moves and negative internal stock quants for the currently active company. Historical movement comparisons use the same company. This prevents a scan from comparing operational activity across separate companies.

## Operational notes

- Scan history is read-only for StockGuard users.
- Alert state changes remain human-supervised.
- The scanner does not modify stock moves or stock quantities.
- The scan log is an operational audit aid, not a tamper-proof compliance ledger.
