from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestStockGuardAlert(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.product = cls.env["product.product"].create({
            "name": "StockGuard Test Product",
            "is_storable": True,
        })
        cls.location = cls.env.ref("stock.stock_location_stock")

    def test_alert_investigation_workflow(self):
        alert = self.env["stockguard.alert"].create({
            "name": "Test unusual movement",
            "alert_type": "large_movement",
            "product_id": self.product.id,
            "location_id": self.location.id,
            "risk_score": 82,
            "explanation": "Test alert explanation.",
        })
        self.assertEqual(alert.state, "new")
        alert.action_start_investigation()
        self.assertEqual(alert.state, "investigating")
        alert.action_resolve()
        self.assertEqual(alert.state, "resolved")
        alert.action_reopen()
        self.assertEqual(alert.state, "new")

    def test_assign_to_current_user(self):
        alert = self.env["stockguard.alert"].create({
            "name": "Assignment test",
            "alert_type": "negative_stock",
            "product_id": self.product.id,
            "location_id": self.location.id,
            "risk_score": 85,
            "explanation": "Test negative stock alert.",
        })
        alert.action_assign_to_me()
        self.assertEqual(alert.assigned_user_id, self.env.user)
