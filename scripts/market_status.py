#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Compute holdings / indices / sector status and merge into data/YYYY-MM-DD.json.

Usage: python scripts/market_status.py [date]   (default: today)
  Reads data/_holdings.json (positions, index & sector proxy tickers),
  pulls 1y daily bars from Yahoo v8 chart (no crumb needed, plain curl),
  and writes keys "holdings", "indices", "sectors" into the day's JSON
  (creating the file if it does not exist yet). Run BEFORE scripts/gen.py.

Per-row fields: sym, name, price, chg1d, chg5d, chg1m, high52, dd52 (drawdown from
52w high, %), plus qty/avg_cost/mkt_value/gl/gl_pct for holdings.
"""
import json, sys, subprocess, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"

def chart(sym):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=1y&interval=1d"
    out = subprocess.run(["curl", "-s", "-A", UA, url], capture_output=True, text=True).stdout
    r = json.loads(out)["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    closes = [c for c in q["close"] if c is not None]
    highs = [h for h in q["high"] if h is not None]
    meta = r["meta"]
    return meta, closes, highs

def pct(a, b):
    return round((a / b - 1) * 100, 2) if a and b else None

def status(sym, name):
    meta, closes, highs = chart(sym)
    price = meta.get("regularMarketPrice") or closes[-1]
    # if the live price equals last close, that bar is "today"; prev = closes[-2]
    last_is_today = abs(closes[-1] - price) < 1e-3 * max(price, 1e-6)
    hist = closes[:-1] if last_is_today else closes   # completed sessions before today
    prev = hist[-1]
    c5 = hist[-5] if len(hist) >= 5 else hist[0]
    c21 = hist[-21] if len(hist) >= 21 else hist[0]
    h52 = max(highs + [price])
    return {"sym": sym, "name": name, "price": round(price, 4),
            "chg1d": pct(price, prev), "chg5d": pct(price, c5), "chg1m": pct(price, c21),
            "high52": round(h52, 4), "dd52": pct(price, h52)}

def main():
    date = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    cfg = json.loads((DATA / "_holdings.json").read_text(encoding="utf-8"))
    out = {"holdings": [], "indices": [], "sectors": []}
    for acct in cfg["accounts"]:
        rows, tv, tb = [], 0.0, 0.0
        for p in acct["positions"]:
            s = status(p["sym"], p["name"])
            s["qty"] = p["qty"]; s["avg_cost"] = p["avg_cost"]
            s["mkt_value"] = round(s["price"] * p["qty"], 2)
            book = p["avg_cost"] * p["qty"]
            s["gl"] = round(s["mkt_value"] - book, 2); s["gl_pct"] = pct(s["mkt_value"], book)
            tv += s["mkt_value"]; tb += book
            rows.append(s); print("  ", s["sym"], s["price"], s["chg1d"], s["gl_pct"])
        for r in rows: r["weight"] = round(r["mkt_value"] / tv * 100, 2) if tv else None
        out["holdings"].append({"name": acct["name"], "currency": acct["currency"], "rows": rows,
                                "total_value": round(tv, 2), "total_book": round(tb, 2),
                                "total_gl": round(tv - tb, 2), "total_gl_pct": pct(tv, tb)})
    for key in ("indices", "sectors"):
        for it in cfg[key]:
            s = status(it["sym"], it["name"]); out[key].append(s); print("  ", s["sym"], s["price"], s["chg1d"])
    f = DATA / f"{date}.json"
    d = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"date": date}
    d.update(out)
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("merged holdings/indices/sectors into", f.name)

if __name__ == "__main__":
    main()
