from odoo import fields, models, _


class StockGuardScanRun(models.Model):
    _name = "stockguard.scan.run"
    _description = "StockGuard Inventory Scan Run"
    _order = "started_at desc, id desc"

    name = fields.Char(required=True, default=lambda self: _("Inventory Scan"))
    state = fields.Selection([("running", "Running"), ("done", "Completed")], default="running", required=True, index=True)
    started_at = fields.Datetime(default=fields.Datetime.now, required=True, index=True)
    finished_at = fields.Datetime(readonly=True)
    duration_seconds = fields.Float(readonly=True)
    lookback_days = fields.Integer(required=True, default=7)
    min_quantity = fields.Float(required=True, default=20.0)
    multiplier = fields.Float(required=True, default=3.0)
    alerts_created = fields.Integer(default=0, readonly=True)
    user_id = fields.Many2one("res.users", default=lambda self: self.env.user, required=True)
    company_id = fields.Many2one("res.company", default=lambda self: self.env.company, required=True, index=True)

    def action_open_alerts(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": _("Alerts from this scan"),
            "res_model": "stockguard.alert",
            "view_mode": "list,form",
            "domain": [("scan_run_id", "=", self.id)],
        }
