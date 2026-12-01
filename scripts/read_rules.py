"""Print a subreddit's rules, read-only.

Reuses the anonymous session of reddit-reader (aebrer/reddit-reader, pinned
commit, never modified here) and asks Reddit's public rules endpoint:
https://oauth.reddit.com/r/<sub>/about/rules

Usage, with reddit-reader's interpreter:
    <py> -I scripts/read_rules.py <sub> [--reader ~/tools/reddit-reader]

Pace and stop rules: see "Reading Reddit" in CLAUDE.md (3 seconds between calls,
stop for an hour at a 429 or at a second 403 in a row).
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Print a subreddit's rules.")
    parser.add_argument("subreddit", help="name, r/name, or subreddit URL")
    parser.add_argument("--reader", default=str(Path.home() / "tools" / "reddit-reader"),
                        help="reddit-reader folder (default: ~/tools/reddit-reader)")
    args = parser.parse_args()

    sys.path.insert(0, str(Path(args.reader).expanduser() / "scripts"))
    try:
        from reddit_fetch import RedditClient, RedditError, normalize_subreddit
    except ImportError:
        print(f"reddit-reader not found in {args.reader}; run scripts/install-reddit-reader.sh",
              file=sys.stderr)
        return 2

    try:
        sub = normalize_subreddit(args.subreddit)
        with RedditClient() as client:
            client._authenticate()
            response = client._request(
                "GET", f"https://oauth.reddit.com/r/{sub}/about/rules", "Rules",
                headers={**client.session_headers, "Authorization": "Bearer " + client.token})
            data = client._json(response, "Rules")
    except RedditError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    rules = data.get("rules")
    if not isinstance(rules, list):
        print("Error: Reddit returned no rules list; the API response may have changed", file=sys.stderr)
        return 1
    print(f"r/{sub}: {len(rules)} rules")
    if not rules:
        print("(no rules set by the moderators)")
    for number, rule in enumerate(rules, 1):
        title = (rule.get("short_name") or "").strip()
        body = (rule.get("description") or "").strip()
        applies = rule.get("kind") or "all"
        print(f"\n{number}. {title} [applies to: {applies}]")
        if body and body != title:
            print("   " + body.replace("\n", "\n   "))
    return 0


if __name__ == "__main__":
    sys.exit(main())
