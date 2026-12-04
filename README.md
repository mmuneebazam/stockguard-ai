# StockGuard AI — Odoo 19 Inventory Anomaly Monitor

**An Odoo 19 custom addon for explainable, human-supervised inventory anomaly monitoring.**

StockGuard highlights unusual inventory activity for review using deterministic rules. It does not prove fraud, reverse stock moves, block transfers, lock users, or alter inventory quantities.

## Features
- Flags unusually large completed stock movements against earlier product movement history.
- Detects negative internal stock quants.
- Creates explainable alerts with risk scores.
- Tracks each scan's parameters, user, company, duration, and alert count.
- Links alerts to the scan that detected them.
- Scopes scans and comparison history to the active company.
- Supports alert assignment, investigation states, filters, and grouping.
- Includes a manual scan wizard and optional daily scheduled scan (disabled by default).

## Requirements
- Odoo 19.0
- Inventory (stock) and Discuss (mail) applications
- StockGuard Analyst or StockGuard Manager group

## Windows installation
Copy the addon folder into D:\odoo19\custom_addons\, ensure that directory is included in addons_path, restart Odoo, update the Apps List, and install **StockGuard AI - Inventory Anomaly Monitor**.

## First scan
Open Inventory → StockGuard → Run Inventory Scan. Start with conservative values, then review alerts and the corresponding scan-history record. Every alert is a heuristic indicator, not proof of wrongdoing.

## Documentation
- [Architecture](docs/ARCHITECTURE.md)
- [Detection rules](docs/DETECTION_RULES.md)
- [Scan audit and company scope](docs/SCAN_AUDIT.md)
- [Installation](docs/INSTALLATION.md)
- [Security model](docs/SECURITY_MODEL.md)
- [Roadmap](docs/ROADMAP.md)
- [Test plan](tests/README.md)

## Testing
An initial Odoo TransactionCase suite is included for alert workflow and assignment. Run it against an isolated Odoo 19 test database. The scanner's stock-movement and negative-quant detection paths still need dedicated integration tests.

## Limitations
This is a starter MVP, not a certified fraud-detection system. Validate access behavior, multi-company behavior, detection thresholds, and performance on a staging database before production use.

## License
LGPL-3
