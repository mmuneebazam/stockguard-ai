from datetime import timedelta

from odoo import api, fields, models, _


class StockGuardScanner(models.AbstractModel):
    _name = "stockguard.scanner"
    _description = "StockGuard Inventory Scanner"

    @api.model
    def scan_inventory_activity(self, lookback_days=7, min_quantity=20.0, multiplier=3.0):
        """Create explainable alerts; never changes stock or blocks operations."""
        since = fields.Datetime.now() - timedelta(days=lookback_days)
        Move = self.env["stock.move"].sudo()
        Alert = self.env["stockguard.alert"].sudo()
        moves = Move.search([("state", "=", "done"), ("date", ">=", fields.Datetime.to_string(since)), ("product_id.type", "=", "consu")])
        created = 0
        for move in moves:
            qty = abs(move.quantity or move.product_uom_qty)
            if qty < min_quantity or not move.product_id:
                continue
            history = Move.search([("id", "!=", move.id), ("product_id", "=", move.product_id.id), ("state", "=", "done"), ("date", ">=", fields.Datetime.to_string(since - timedelta(days=30))), ("date", "<", move.date)])
            if not history:
                continue
            avg_qty = sum(abs(item.quantity or item.product_uom_qty) for item in history) / len(history)
            if avg_qty <= 0 or qty < avg_qty * multiplier:
                continue
            if Alert.search_count([("move_id", "=", move.id), ("alert_type", "=", "large_movement")]):
                continue
            score = min(95, int(55 + ((qty / avg_qty) - multiplier) * 8))
            location = move.location_dest_id if move.location_dest_id.usage == "internal" else move.location_id
            Alert.create({"name": _("Unusually large movement: %s") % move.product_id.display_name, "alert_type": "large_movement", "product_id": move.product_id.id, "location_id": location.id, "picking_id": move.picking_id.id, "move_id": move.id, "quantity": qty, "risk_score": score, "explanation": _("This completed movement is %(ratio).1fx the average quantity of %(count)s earlier completed moves in the comparison window. This is a statistical flag, not proof of fraud.") % {"ratio": qty / avg_qty, "count": len(history)}, "company_id": move.company_id.id or self.env.company.id})
            created += 1

        quants = self.env["stock.quant"].sudo().search([("quantity", "<", 0), ("location_id.usage", "=", "internal"), ("product_id.type", "=", "consu")])
        for quant in quants:
            domain = [("alert_type", "=", "negative_stock"), ("product_id", "=", quant.product_id.id), ("location_id", "=", quant.location_id.id), ("state", "in", ["new", "investigating"])]
            if Alert.search_count(domain):
                continue
            Alert.create({"name": _("Negative stock: %s") % quant.product_id.display_name, "alert_type": "negative_stock", "product_id": quant.product_id.id, "location_id": quant.location_id.id, "quantity": quant.quantity, "risk_score": 85, "explanation": _("An internal stock quant is negative by %(qty)s %(uom)s. Check reservations, operation history, and stock adjustments before taking action.") % {"qty": abs(quant.quantity), "uom": quant.product_uom_id.name}, "company_id": quant.company_id.id or self.env.company.id})
            created += 1
        return created


class StockGuardScanWizard(models.TransientModel):
    _name = "stockguard.scan.wizard"
    _description = "Run StockGuard Inventory Scan"
    lookback_days = fields.Integer(default=7, required=True)
    min_quantity = fields.Float(default=20.0, required=True)
    multiplier = fields.Float(default=3.0, required=True)

    def action_scan(self):
        self.ensure_one()
        if self.lookback_days < 1 or self.min_quantity <= 0 or self.multiplier <= 1:
            from odoo.exceptions import ValidationError
            raise ValidationError(_("Use at least 1 day, a positive minimum quantity, and a multiplier greater than 1."))
        count = self.env["stockguard.scanner"].scan_inventory_activity(self.lookback_days, self.min_quantity, self.multiplier)
        return {"type": "ir.actions.client", "tag": "display_notification", "params": {"title": _("StockGuard Scan Complete"), "message": _("%s new alert(s) created.") % count, "type": "success", "sticky": False, "next": {"type": "ir.actions.act_window_close"}}}
