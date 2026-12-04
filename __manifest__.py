{
    "name": "StockGuard AI - Inventory Anomaly Monitor",
    "version": "19.0.1.0.0",
    "category": "Inventory/Inventory",
    "summary": "Detect unusual inventory movements and negative stock conditions",
    "description": "A human-supervised inventory monitoring MVP with explainable, rule-based risk scoring.",
    "author": "Muneeb Azam",
    "license": "LGPL-3",
    "depends": ["stock"],
    "data": [
        "security/stockguard_security.xml",
        "security/ir.model.access.csv",
        "views/stockguard_alert_views.xml",
        "views/stockguard_menu.xml",
        "data/stockguard_cron.xml",
    ],
    "installable": True,
    "application": True,
}
