#!/usr/bin/env python3
"""Latest posts of public Instagram profiles, through the Apify Actor johnveds15/instagram-public-posts. Standard library only."""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

URL = "https://api.apify.com/v2/acts/johnveds15~instagram-public-posts/run-sync-get-dataset-items"


def main() -> None:
    names = sys.argv[1:] or ["nasa", "natgeo"]
    req = urllib.request.Request(
        URL,
        data=json.dumps({"usernames": names, "maxPostsPerTarget": 6}).encode(),
        headers={"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=320) as res:
        rows = json.load(res)
    for row in sorted(rows, key=lambda r: r["likeCount"] or 0, reverse=True):
        day = datetime.fromtimestamp(row["timestamp"], tz=timezone.utc).date()
        print(f"{row['scrapeTarget']:<12} {day}  likes {row['likeCount']}  comments {row['commentCount']}  {row['url']}")


if __name__ == "__main__":
    main()
