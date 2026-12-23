#!/usr/bin/env python3
"""
Fetch Japanese community tournaments from the official start.gg GraphQL API.

Usage:
    STARTGG_TOKEN=<your_token> python3 scripts/fetch_startgg.py
"""

import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API_URL = "https://api.start.gg/gql/alpha"
REPO = Path(__file__).resolve().parent.parent
RAW_DIR = REPO / "raw" / "sources"

QUERY = """
query TournamentsByCountry($page: Int!, $perPage: Int!, $cCode: String!, $after: Timestamp!, $before: Timestamp!) {
  tournaments(query: {
    page: $page
    perPage: $perPage
    filter: {
      countryCode: $cCode
      afterDate: $after
      beforeDate: $before
    }
  }) {
    pageInfo {
      total
      totalPages
    }
    nodes {
      id
      name
      slug
      startAt
      endAt
      numAttendees
      city
      addrState
      venueName
      isOnline
      events {
        name
        numEntrants
        videogame {
          id
          name
        }
      }
    }
  }
}
"""


def gql_request(token: str, variables: dict) -> dict:
    payload = json.dumps({"query": QUERY, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
            "User-Agent": "japan-community-tournament-wiki/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_year(token: str, year: int, max_pages: int = 10, per_page: int = 50, min_attendees: int = 16) -> list:
    after = int(datetime(year, 1, 1, tzinfo=timezone.utc).timestamp())
    before = int(datetime(year, 12, 31, 23, 59, 59, tzinfo=timezone.utc).timestamp())
    results = []
    for page in range(1, max_pages + 1):
        data = gql_request(token, {
            "page": page,
            "perPage": per_page,
            "cCode": "JP",
            "after": after,
            "before": before,
        })
        if "errors" in data:
            print(f"[{year} p{page}] GraphQL errors: {data['errors']}", file=sys.stderr)
            break
        t = data["data"]["tournaments"]
        nodes = t["nodes"] or []
        total = t["pageInfo"]["total"]
        total_pages = t["pageInfo"]["totalPages"]
        print(f"[{year}] page {page}/{total_pages} (total={total}, got={len(nodes)})")
        if not nodes:
            break
        for n in nodes:
            att = n.get("numAttendees") or 0
            if year < 2027 and att < min_attendees:
                continue
            results.append(n)
        if page >= total_pages:
            break
        time.sleep(0.8)  # respect rate limit (80 req/min)
    return results


def main():
    token = os.environ.get("STARTGG_TOKEN", "").strip()
    if not token:
        print("Error: STARTGG_TOKEN environment variable is required.", file=sys.stderr)
        sys.exit(1)

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for year, max_p, min_att in [(2025, 10, 48), (2026, 15, 32), (2027, 3, 1)]:
        nodes = fetch_year(token, year, max_pages=max_p, per_page=40, min_attendees=min_att)
        out_path = RAW_DIR / f"startgg-jp-{year}.json"
        out_path.write_text(json.dumps(nodes, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Saved {len(nodes)} tournaments -> {out_path}")


if __name__ == "__main__":
    main()
