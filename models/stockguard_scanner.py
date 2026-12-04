from datetime import timedelta

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class StockGuardScanner(models.AbstractModel):
    _name = "stockguard.scanner"
    _description = "StockGuard Inventory Scanner"

    @api.model
    def scan_inventory_activity(self, lookback_days=7, min_quantity=20.0, multiplier=3.0):
        """Create explainable alerts without changing inventory operations."""
        if lookback_days < 1 or min_quantity <= 0 or multiplier <= 1:
            raise ValidationError(_("Use at least 1 day, a positive minimum quantity, and a multiplier greater than 1."))

        company = self.env.company
        started_at = fields.Datetime.now()
        since = started_at - timedelta(days=lookback_days)
        ScanRun = self.env["stockguard.scan.run"].sudo()
        Move = self.env["stock.move"].sudo()
        Alert = self.env["stockguard.alert"].sudo()
        run = ScanRun.create({
            "name": _("Inventory Scan - %s") % fields.Datetime.to_string(started_at),
            "lookback_days": lookback_days,
            "min_quantity": min_quantity,
            "multiplier": multiplier,
            "company_id": company.id,
            "user_id": self.env.user.id,
        })
        created = 0
        moves = Move.search([
            ("state", "=", "done"),
            ("date", ">=", fields.Datetime.to_string(since)),
            ("product_id.type", "=", "consu"),
            ("company_id", "=", company.id),
        ])
        for move in moves:
            qty = abs(move.quantity or move.product_uom_qty)
            if qty < min_quantity or not move.product_id:
                continue
            history = Move.search([
                ("id", "!=", move.id),
                ("product_id", "=", move.product_id.id),
                ("state", "=", "done"),
                ("date", ">=", fields.Datetime.to_string(since - timedelta(days=30))),
                ("date", "<", move.date),
                ("company_id", "=", company.id),
            ])
            if not history:
                continue
            avg_qty = sum(abs(item.quantity or item.product_uom_qty) for item in history) / len(history)
            if avg_qty <= 0 or qty < avg_qty * multiplier:
                continue
            if Alert.search_count([("move_id", "=", move.id), ("alert_type", "=", "large_movement")]):
                continue
            score = min(95, int(55 + ((qty / avg_qty) - multiplier) * 8))
            location = move.location_dest_id if move.location_dest_id.usage == "internal" else move.location_id
            Alert.create({
                "name": _("Unusually large movement: %s") % move.product_id.display_name,
                "alert_type": "large_movement",
                "product_id": move.product_id.id,
                "location_id": location.id,
                "picking_id": move.picking_id.id,
                "move_id": move.id,
                "scan_run_id": run.id,
                "quantity": qty,
                "risk_score": score,
                "explanation": _("This completed movement is %(ratio).1fx the average quantity of %(count)s earlier completed moves in the comparison window. This is a statistical flag, not proof of fraud.") % {"ratio": qty / avg_qty, "count": len(history)},
                "company_id": company.id,
            })
            created += 1

        quants = self.env["stock.quant"].sudo().search([
            ("quantity", "<", 0),
            ("location_id.usage", "=", "internal"),
            ("product_id.type", "=", "consu"),
            ("company_id", "=", company.id),
        ])
        for quant in quants:
            domain = [
                ("alert_type", "=", "negative_stock"),
                ("product_id", "=", quant.product_id.id),
                ("location_id", "=", quant.location_id.id),
                ("company_id", "=", company.id),
                ("state", "in", ["new", "investigating"]),
            ]
            if Alert.search_count(domain):
                continue
            Alert.create({
                "name": _("Negative stock: %s") % quant.product_id.display_name,
                "alert_type": "negative_stock",
                "product_id": quant.product_id.id,
                "location_id": quant.location_id.id,
                "scan_run_id": run.id,
                "quantity": quant.quantity,
                "risk_score": 85,
                "explanation": _("An internal stock quant is negative by %(qty)s %(uom)s. Check reservations, operation history, and stock adjustments before taking action.") % {"qty": abs(quant.quantity), "uom": quant.product_uom_id.name},
                "company_id": company.id,
            })
            created += 1

        finished_at = fields.Datetime.now()
        run.write({
            "state": "done",
            "finished_at": finished_at,
            "duration_seconds": (finished_at - started_at).total_seconds(),
            "alerts_created": created,
        })
        return created


class StockGuardScanWizard(models.TransientModel):
    _name = "stockguard.scan.wizard"
    _description = "Run StockGuard Inventory Scan"

    lookback_days = fields.Integer(default=7, required=True)
    min_quantity = fields.Float(default=20.0, required=True)
    multiplier = fields.Float(default=3.0, required=True)

    def action_scan(self):
        self.ensure_one()
        count = self.env["stockguard.scanner"].scan_inventory_activity(
            self.lookback_days, self.min_quantity, self.multiplier
        )
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": _("StockGuard Scan Complete"),
                "message": _("%s new alert(s) created.") % count,
                "type": "success",
                "sticky": False,
                "next": {"type": "ir.actions.act_window_close"},
            },
        }
