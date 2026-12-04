# StockGuard AI — Odoo 19 Inventory Anomaly Monitor

StockGuard is an Odoo 19 add-on MVP that highlights unusual inventory activity for human review. The current implementation uses transparent, deterministic rules. It does **not** use an LLM and does not claim to prove fraud.

## MVP features

- Flags completed stock moves whose quantity is at least a configurable multiple of the product's earlier average movement.
- Flags negative internal stock quants.
- Assigns an explainable risk score and stores the reason for each alert.
- Provides an investigation workflow: New → Investigating → Resolved / False Positive.
- Includes a manual scan wizard and an optional daily scheduled scan (disabled by default).
- Does not reverse stock moves, block transfers, lock users, or change inventory quantities.

## Requirements

- Odoo 19.0 source installation
- `stock` application installed
- A user in the StockGuard Analyst or StockGuard Manager group

## Install on Windows (example)

Copy the `stockguard_ai` folder into your custom addons directory, for example:

`D:\odoo19\custom_addons\stockguard_ai`

Confirm that the custom addons directory is included in `addons_path` in `odoo.conf`. Restart Odoo, activate Developer Mode, open Apps, click **Update Apps List**, search for **StockGuard AI - Inventory Anomaly Monitor**, and install it.

## First test

1. Open Inventory → StockGuard → Run Inventory Scan.
2. Start with `7` lookback days, `20` minimum units, and `3` movement multiplier.
3. Run the scan and open Inventory Alerts.
4. Review the explanation and related transfer before changing the alert state.

The scanner compares each completed move with earlier completed moves for the same product in a 30-day comparison window. A product without earlier movement history is skipped for the large-movement rule. Negative stock is checked independently.

## Scheduled scan

The daily cron is intentionally disabled by default. A manager can enable **StockGuard: Inventory Anomaly Scan** under Settings → Technical → Automation → Scheduled Actions after validating the rules on a test database.

## Important limitations

- This is a starter MVP, not a certified fraud-detection system.
- A large movement or negative quant can be legitimate. Alerts require human investigation.
- Thresholds are simple heuristics and may need company-specific tuning.
- The current version does not yet include a dedicated OWL dashboard, forecasting, email notifications, or LLM-generated summaries.
- Multi-company, high-volume, and production behavior should be validated on a staging database before deployment.

## Suggested next milestones

1. Add configuration records for per-company thresholds.
2. Add tests using Odoo's `TransactionCase` and stock test helpers.
3. Add alert deduplication for negative quants with a stable quant reference.
4. Add an OWL dashboard with trends and drill-downs.
5. Add optional AI-generated investigation summaries with strict access controls and human approval.

## License

LGPL-3
