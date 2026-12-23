# drawdown-episodes

Find complete and ongoing drawdown episodes with dated peak, trough, and recovery boundaries.

This zero-dependency Python tool is designed for analysts, data engineers, and developers working with explicit, local finance data. It makes no network calls, does not place orders, and is not investment, legal or tax advice.

## Quick start

Python 3.10+; no package installation required.

```sh
git clone https://github.com/1samyak/drawdown-episodes.git
cd drawdown-episodes
python drawdowns.py example.json
python -m unittest -v
```

Use `-` to read JSON from stdin. Successful output is JSON; malformed or unsupported input returns exit status 2 and a diagnostic to stderr. Decimal results are represented as strings to avoid float rounding.

## Input and output

```json
{
  "observations": [
    {
      "date": "2026-01-01",
      "value": "100"
    },
    {
      "date": "2026-01-05",
      "value": "80"
    },
    {
      "date": "2026-02-01",
      "value": "105"
    },
    {
      "date": "2026-02-15",
      "value": "90"
    },
    {
      "date": "2026-02-21",
      "value": "95"
    }
  ]
}
```

The included [example output](example-output.json) is generated from this synthetic fixture.

Supply a positive, cash-flow-adjusted wealth index or total-return price series. Input rows can be unordered; duplicate dates and nonpositive values are refused. Drawdown is trough divided by prior peak minus one. Equal peaks reset the next episode's peak date to the latest equal high; equal troughs keep the earliest low. Recovery means a later observed value at or above the prior peak. Date differences use calendar days, not trading sessions, and recoveries between samples cannot be inferred. Ongoing episodes have null recovery length. Raw portfolio balances with deposits/withdrawals should not be used.

## License

MIT. See [LICENSE](LICENSE).
