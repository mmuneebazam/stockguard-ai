# Tests

This MVP archive does not currently include an automated Odoo test suite.

Before production deployment, add Odoo `TransactionCase` tests covering:
- Large movement detection with and without earlier product movement history.
- Minimum quantity and multiplier boundaries.
- Negative internal quant detection.
- Alert deduplication behavior.
- Scan wizard input validation.
- Analyst and manager access permissions.

Run tests against an isolated Odoo 19 test database. Python syntax checks are not a substitute for Odoo integration tests.
