"""Print a user's public posts and comments, as a logged-out stranger sees them.

Reuses the anonymous session of reddit-reader (aebrer/reddit-reader, pinned
commit, never modified here) and asks Reddit's public profile listing:
https://oauth.reddit.com/user/<name>/overview

Used by account-health: a profile that shows the person's activity is not
shadowbanned (a shadowbanned profile is not found by strangers). The account
page (/user/<name>/about: age, exact karma) is refused to anonymous sessions,
so karma still comes from the person.

Usage, with reddit-reader's interpreter:
    <py> -I scripts/read_profile.py <name> [--limit 100] [--full] [--reader ~/tools/reddit-reader]

Pace and stop rules: see "Reading Reddit" in CLAUDE.md (3 seconds between calls,
stop for an hour at a 429 or at a second 403 in a row).
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
import time


def main() -> int:
    parser = argparse.ArgumentParser(description="Print a user's public posts and comments.")
    parser.add_argument("user", help="name, u/name, or profile URL")
    parser.add_argument("--limit", type=int, default=100, help="items to read, 1 to 100 (default 100)")
    parser.add_argument("--full", action="store_true", help="print whole texts, not the first 160 characters")
    parser.add_argument("--reader", default=str(Path.home() / "tools" / "reddit-reader"),
                        help="reddit-reader folder (default: ~/tools/reddit-reader)")
    args = parser.parse_args()

    sys.path.insert(0, str(Path(args.reader).expanduser() / "scripts"))
    try:
        from reddit_fetch import RedditClient, RedditError
    except ImportError:
        print(f"reddit-reader not found in {args.reader}; run scripts/install-reddit-reader.sh",
              file=sys.stderr)
        return 2

    name = args.user.strip().rstrip("/").split("/")[-1]
    if name.lower().startswith("u/"):
        name = name[2:]
    limit = max(1, min(args.limit, 100))

    try:
        with RedditClient() as client:
            client._authenticate()
            response = client._request(
                "GET", f"https://oauth.reddit.com/user/{name}/overview?limit={limit}&sort=new&raw_json=1",
                "Profile", headers={**client.session_headers, "Authorization": "Bearer " + client.token})
            data = client._json(response, "Profile")
    except RedditError as error:
        print(f"Error: {error}", file=sys.stderr)
        print("A 404 on an account that has activity points to a shadowban or a suspension.", file=sys.stderr)
        return 1

    children = (data.get("data") or {}).get("children")
    if not isinstance(children, list):
        print("Error: Reddit returned no listing; the API response may have changed", file=sys.stderr)
        return 1

    posts = sum(1 for child in children if child.get("kind") == "t3")
    print(f"u/{name}: {len(children)} public items seen logged out "
          f"({posts} posts, {len(children) - posts} comments)")
    if not children:
        print("(empty profile: if the account has activity, suspect a shadowban)")
    for child in children:
        item = child.get("data") or {}
        is_post = child.get("kind") == "t3"
        date = time.strftime("%Y-%m-%d %H:%M", time.gmtime(item.get("created_utc") or 0))
        title = (item.get("title") if is_post else item.get("link_title")) or ""
        text = (item.get("selftext") if is_post else item.get("body")) or ""
        if not args.full:
            text = text.replace("\n", " ")[:160]
        extra = f", {item.get('num_comments', 0)} comments" if is_post else ""
        print(f"\n{date} UTC | r/{item.get('subreddit')} | {'post' if is_post else 'comment'} "
              f"| score {item.get('score')}{extra}")
        print(f"  thread: {title}")
        print(f"  https://www.reddit.com{item.get('permalink', '')}")
        if text:
            print("  " + text.replace("\n", "\n  "))
    return 0


if __name__ == "__main__":
    sys.exit(main())
