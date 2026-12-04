from odoo import fields, models


class StockGuardAlert(models.Model):
    _name = "stockguard.alert"
    _description = "StockGuard Inventory Alert"
    _order = "risk_score desc, detected_at desc"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(required=True, tracking=True)
    alert_type = fields.Selection([
        ("large_movement", "Unusually Large Movement"),
        ("negative_stock", "Negative Stock"),
    ], required=True, index=True)
    product_id = fields.Many2one("product.product", required=True, index=True)
    location_id = fields.Many2one("stock.location", string="Location", index=True)
    picking_id = fields.Many2one("stock.picking", string="Transfer")
    move_id = fields.Many2one("stock.move", string="Stock Move", index=True)
    scan_run_id = fields.Many2one("stockguard.scan.run", string="Detected In", index=True, ondelete="set null")
    quantity = fields.Float(digits="Product Unit of Measure")
    risk_score = fields.Integer(default=0, required=True, tracking=True)
    explanation = fields.Text(required=True)
    state = fields.Selection([
        ("new", "New"),
        ("investigating", "Investigating"),
        ("resolved", "Resolved"),
        ("false_positive", "False Positive"),
    ], default="new", required=True, tracking=True, index=True)
    detected_at = fields.Datetime(default=fields.Datetime.now, required=True, index=True)
    company_id = fields.Many2one("res.company", default=lambda self: self.env.company, required=True, index=True)
    assigned_user_id = fields.Many2one("res.users", string="Assigned To", tracking=True)

    _sql_constraints = [
        ("stockguard_move_type_unique", "unique(move_id, alert_type)",
         "An alert of this type already exists for this stock move.")
    ]

    def action_start_investigation(self):
        self.write({"state": "investigating"})

    def action_resolve(self):
        self.write({"state": "resolved"})

    def action_mark_false_positive(self):
        self.write({"state": "false_positive"})

    def action_reopen(self):
        self.write({"state": "new"})

    def action_assign_to_me(self):
        self.write({"assigned_user_id": self.env.user.id})
