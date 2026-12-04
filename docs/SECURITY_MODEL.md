# Security Model

## Roles
- **StockGuard Analyst**: intended for users who review alerts and operate the scan wizard.
- **StockGuard Manager**: intended for users who administer the workflow and have manager-level alert permissions.

## Human-supervised operation
StockGuard reports anomalies; it does not automatically reverse stock movements, block transfers, lock accounts, or adjust stock quantities. Users must inspect linked operational records and decide what action is appropriate.

## Deployment cautions
- Assign groups only to users who need them.
- Validate access behavior in a staging database.
- Review multi-company behavior before production use.
- Perform a security review before use with sensitive business data.
