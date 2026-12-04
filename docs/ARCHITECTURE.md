# Architecture

StockGuard AI is an Odoo 19 add-on that reads inventory activity and creates reviewable alert records.

## Components
- `stockguard.alert`: persistent alert records, state transitions, chatter tracking, and links to related inventory records.
- `stockguard.scanner`: abstract model that evaluates completed stock moves and internal negative quants.
- `stockguard.scan.wizard`: transient model that validates scan parameters and invokes the scanner.
- XML views and menus provide alert lists, investigation forms, the scan wizard, and Inventory navigation.
- An optional daily scheduled action is disabled by default.

## Data flow
1. A permitted user starts a manual scan or a manager enables the scheduled action.
2. The scanner reads completed stock moves and internal stock quants.
3. Deterministic rules evaluate each candidate.
4. The scanner creates an alert with a score and plain-language explanation.
5. An analyst reviews linked records and updates the investigation state.

The scanner does not write stock quantities or alter stock moves.
