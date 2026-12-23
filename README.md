# Drawdown Episodes

Maximum drawdown alone does not say how long a portfolio stayed underwater. This utility finds individual episodes and reports the observed peak, trough, recovery date and calendar-day duration, including an unfinished episode.

```sh
python drawdowns.py example.json
```

The [five-point wealth series](example.json) drops from 100 to 80, recovers above 100, then drops again. [Expected output](example-output.json):

| Episode | Depth | Peak to end | Recovered |
|---|---:|---:|---|
| Jan 1 – Feb 1 | -20% | 31 calendar days | yes |
| Feb 1 – Feb 21 | -14.29% | 20 calendar days | no |

## Series assumptions

Supply observations as ISO date/positive value pairs on a cashflow-adjusted wealth index or a total-return price series. Unordered records are sorted; duplicate or nonpositive values are rejected. Depth is trough divided by peak minus 1.

An observation equal to or above the peak closes an episode. The latest equal high starts the next peak interval, while the earliest equal trough is kept. Active episodes end at the last observation and have a null recovery duration.

Durations are calendar days rather than trading sessions. Recoveries between samples are unknowable; deposits or withdrawals in unadjusted account balances distort this interpretation. Past observations are not forecasts.

## Use in Python

```python
import json
from drawdowns import analyze
with open("example.json") as f:
    report = analyze(json.load(f))
print(report["episodes"][0]["days_underwater"])  # 31
```

Python 3.10+; no additional packages. JSON from path (or - for stdin) is returned on stdout; Decimal results are strings. Invalid input exits 2.

```sh
python -m unittest -v
```

Fixtures are synthetic. No network calls or order placement; not investment, legal or tax advice.

[MIT License](LICENSE).
