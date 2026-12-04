# StockGuard AI — Odoo 19 Inventory Anomaly Monitor

**An Odoo 19 custom addon for explainable, human-supervised inventory anomaly monitoring.**

StockGuard highlights unusual inventory activity for review using transparent deterministic rules. It does not use an LLM, prove fraud, reverse stock moves, block transfers, lock users, or alter inventory quantities.

## Features
- Flags completed stock moves at or above a configurable multiple of earlier average movement.
- Detects negative internal stock quants.
- Creates explainable alerts with risk scores.
- Supports New → Investigating → Resolved / False Positive workflow.
- Includes a manual scan wizard and optional daily scheduled scan (disabled by default).

## Requirements
- Odoo 19.0
- Inventory (`stock`) application
- StockGuard Analyst or StockGuard Manager group

## Windows installation
Copy `stockguard_ai` into `D:\odoo19\custom_addons\`, ensure that directory is in `addons_path`, restart Odoo, update the Apps List, and install **StockGuard AI - Inventory Anomaly Monitor**.

## First scan
Open Inventory → StockGuard → Run Inventory Scan. A conservative starting point is 7 lookback days, 20 minimum units, and a 3x movement multiplier. Review every alert and its related transfer before taking action.

## Documentation
- [Architecture](docs/ARCHITECTURE.md)
- [Detection rules](docs/DETECTION_RULES.md)
- [Installation](docs/INSTALLATION.md)
- [Security model](docs/SECURITY_MODEL.md)
- [Roadmap](docs/ROADMAP.md)
- [Test plan](tests/README.md)

## Limitations
This is a starter MVP, not a certified fraud-detection system. Alerts are heuristic indicators, not proof of wrongdoing. Validate thresholds, access behavior, multi-company behavior, and performance on a staging database before production use. An automated Odoo integration test suite is not included yet.

## License
LGPL-3
