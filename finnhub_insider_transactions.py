"""
Fetch insider transactions for a stock symbol from Finnhub.

Get a free API key at https://finnhub.io/register, then either:
  export FINNHUB_API_KEY=your_key_here
or pass it with --token.

Usage:
  python finnhub_insider_transactions.py --symbol NFLX
  python finnhub_insider_transactions.py --symbol NFLX --from 2025-01-01 --to 2026-07-20
"""
import argparse
import json
import os
import sys

import requests

BASE_URL = "https://finnhub.io/api/v1/stock/insider-transactions"


def fetch_insider_transactions(symbol: str, token: str, date_from: str | None = None, date_to: str | None = None) -> dict:
    params = {"symbol": symbol, "token": token}
    if date_from:
        params["from"] = date_from
    if date_to:
        params["to"] = date_to

    resp = requests.get(BASE_URL, params=params, timeout=15)

    if resp.status_code == 403:
        raise SystemExit(
            "403 Forbidden: your API key/plan does not have access to this endpoint. "
            "Insider Transactions may require a paid Finnhub plan for your account."
        )
    resp.raise_for_status()
    return resp.json()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--symbol", default="NFLX")
    parser.add_argument("--from", dest="date_from", default=None)
    parser.add_argument("--to", dest="date_to", default=None)
    parser.add_argument("--token", default=os.environ.get("FINNHUB_API_KEY"))
    args = parser.parse_args()

    if not args.token:
        sys.exit("Missing API key. Set FINNHUB_API_KEY env var or pass --token.")

    data = fetch_insider_transactions(args.symbol, args.token, args.date_from, args.date_to)

    print(json.dumps(data, indent=2)[:2000])
    print(f"\nTotal records returned: {len(data.get('data', []))}")


if __name__ == "__main__":
    main()
