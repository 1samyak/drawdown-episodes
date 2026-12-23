"""Find complete and ongoing drawdown episodes with dated peak, trough, and recovery boundaries."""
import argparse
import json
import math
import sys
from datetime import date
from decimal import Decimal, InvalidOperation

def num(x):
    if isinstance(x, bool) or x is None:
        raise ValueError("expected a finite number")
    try:
        d = Decimal(str(x))
    except (InvalidOperation, ValueError):
        raise ValueError(f"invalid number: {x!r}") from None
    if not d.is_finite():
        raise ValueError("expected a finite number")
    return d

def iso(s):
    if not isinstance(s, str):
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    d = date.fromisoformat(s)
    if d.isoformat() != s:
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    return d

def unique_keys(mapping):
    out = {}
    for k, v in mapping:
        if k in out:
            raise ValueError(f"duplicate JSON key: {k}")
        out[k] = v
    return out

def analyze(data):
    observations=[]
    seen=set()
    for row in data["observations"]:
        d=iso(row["date"]); v=num(row["value"])
        if d in seen or v<=0:raise ValueError("unique dates and positive adjusted wealth values required")
        seen.add(d);observations.append((d,v))
    if not observations:raise ValueError("observations required")
    observations.sort()
    peak_date,peak=observations[0]; active=None;episodes=[]
    def finish(end, recovered):
        trough_date,trough=active
        return {"peak_date":peak_date.isoformat(),"trough_date":trough_date.isoformat(),
                "end_date":end.isoformat(),"recovered":recovered,"depth":trough/peak-1,
                "days_to_trough":(trough_date-peak_date).days,
                "days_underwater":(end-peak_date).days,
                "days_from_trough_to_recovery":(end-trough_date).days if recovered else None}
    for d,v in observations[1:]:
        if v>=peak:
            if active:
                episodes.append(finish(d,True));active=None
            peak_date,peak=d,v
        elif active is None or v<active[1]:
            active=(d,v)
    if active:episodes.append(finish(observations[-1][0],False))
    deepest=min((x["depth"] for x in episodes),default=Decimal(0))
    return {"max_drawdown":deepest,"episodes":episodes,"latest_value":observations[-1][1],"n_observations":len(observations)}

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.strip())
    p.add_argument("input", help="JSON path, or - for stdin")
    args = p.parse_args(argv)
    try:
        if args.input == "-":
            data = json.load(sys.stdin, object_pairs_hook=unique_keys)
        else:
            with open(args.input, encoding="utf-8") as f:
                data = json.load(f, object_pairs_hook=unique_keys)
        result = analyze(data)
        print(json.dumps(result, indent=2, sort_keys=True, default=str, allow_nan=False))
        return 0
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, ArithmeticError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
