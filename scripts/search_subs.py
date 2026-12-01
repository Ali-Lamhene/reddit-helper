"""Search subreddit names and descriptions for a list of words, read-only.

Reuses the anonymous session of reddit-reader (aebrer/reddit-reader, pinned
commit, never modified here) and asks Reddit's public subreddit search:
https://oauth.reddit.com/subreddits/search?q=<word>

Used by the niche skill to widen the search for communities: the word family
(amazigh, imazighen, berber...), what the words evoke (algeria, algerians...)
and their spelling or language variants.

Usage, with reddit-reader's interpreter:
    <py> -I scripts/search_subs.py <word> [<word> ...] [--limit 25] [--min-subs 0] [--out FILE]

Pace: 3 seconds between calls, no cap on the number of calls. A 403 is retried
once; a second 403 in a row stops the run (wait an hour). A 429 stops at once.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time


def main() -> int:
    parser = argparse.ArgumentParser(description="Search subreddit names for several words.")
    parser.add_argument("words", nargs="+", help="words to search, one call each")
    parser.add_argument("--limit", type=int, default=25, help="results per word (max 100)")
    parser.add_argument("--min-subs", type=int, default=0, help="hide subs below this member count")
    parser.add_argument("--out", help="also save the results as JSON to this file")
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

    found: dict[str, dict] = {}
    calls = 0
    stopped = None
    with RedditClient() as client:
        try:
            client._authenticate()
        except RedditError as error:
            print(f"Error: {error}", file=sys.stderr)
            return 1
        for word in args.words:
            data = None
            for attempt in (1, 2):
                if calls:
                    time.sleep(3)
                calls += 1
                try:
                    response = client._request(
                        "GET", "https://oauth.reddit.com/subreddits/search", "Subreddit search",
                        params={"q": word, "limit": min(args.limit, 100), "include_over_18": "off",
                                "raw_json": 1},
                        headers={**client.session_headers, "Authorization": "Bearer " + client.token})
                    data = client._json(response, "Subreddit search")
                    break
                except RedditError as error:
                    text = str(error)
                    if "HTTP 429" in text:
                        stopped = f"429 on '{word}': stop every call for at least an hour"
                    elif "HTTP 403" in text and attempt == 1:
                        print(f"403 on '{word}', retrying once", file=sys.stderr)
                        continue
                    elif "HTTP 403" in text:
                        stopped = f"second 403 on '{word}': stop every call for at least an hour"
                    else:
                        print(f"Error on '{word}': {text}", file=sys.stderr)
                    break
            if stopped:
                break
            if not data:
                continue
            for child in data.get("data", {}).get("children", []):
                sub = child.get("data", {})
                name = sub.get("display_name")
                if not name:
                    continue
                entry = found.setdefault(name, {
                    "name": name,
                    "subscribers": sub.get("subscribers") or 0,
                    "description": (sub.get("public_description") or sub.get("title") or "").strip(),
                    "lang": sub.get("lang"),
                    "words": [],
                })
                entry["words"].append(word)

    rows = sorted((e for e in found.values() if e["subscribers"] >= args.min_subs),
                  key=lambda e: e["subscribers"], reverse=True)
    for e in rows:
        desc = " ".join(e["description"].split())[:110]
        print(f"r/{e['name']} | {e['subscribers']} members | {e['lang'] or '?'} | "
              f"found by: {', '.join(e['words'])} | {desc}")
    print(f"\n{calls} calls; {len(rows)} subs shown ({len(found)} found)")
    if args.out:
        Path(args.out).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"saved to {args.out}")
    if stopped:
        print(f"STOPPED: {stopped}", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
