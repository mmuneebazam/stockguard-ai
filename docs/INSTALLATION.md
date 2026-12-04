# Installation Guide

1. Ensure Odoo 19.0 and the Inventory (`stock`) application are installed.
2. Copy the `stockguard_ai` directory into a directory listed in `addons_path`.
3. Restart Odoo, enable Developer Mode, open Apps, and select **Update Apps List**.
4. Search for **StockGuard AI - Inventory Anomaly Monitor** and install it.
5. Assign the StockGuard Analyst or StockGuard Manager group to intended users.

## Windows example
Place the addon at `D:\odoo19\custom_addons\stockguard_ai` and confirm `D:/odoo19/custom_addons` is in the Odoo `addons_path`.

Validate on a development database first. Run a manual scan with conservative thresholds and review generated alerts before enabling the scheduled action.
