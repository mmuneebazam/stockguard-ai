# Detection Rules

## Unusually large completed movement
The scanner considers completed moves in the requested lookback period. It skips quantities below the configured minimum and compares a candidate with earlier completed moves for the same product in a 30-day comparison window. An alert is created when the candidate quantity is at least the configured multiplier times the earlier average quantity. The score is capped at 95 and the explanation records the observed ratio and history count. A product without earlier movement history is skipped for this rule.

## Negative internal stock
The scanner separately checks internal stock quants with a negative quantity. It creates an alert when no active new/investigating alert already exists for the same product and location.

## Interpretation
These rules are heuristic indicators. A large movement or negative quant can have a legitimate operational explanation. A risk score is prioritization support, not a probability of fraud or proof of wrongdoing.
