"""Find the people of a niche, then where else they post (niche skill, step 3b).

Read-only, through reddit-reader's anonymous session (never modified here):
1. searches inside one subreddit for words specific to the target (region, local
   brands, providers), over all time;
2. reads the threads found and keeps their authors, and the commenters whose words
   match the target;
3. reads the public activity of the most relevant ones (scripts/read_profile.py)
   and counts which subreddits come back in several profiles.

Nobody is contacted. Results go to a private folder (never commit them).

Usage, from the repo root, with reddit-reader's interpreter:
    <py> -I scripts/find_people.py <sub> --query "ontario" --query "canada" \
        --match "ontario|toronto|canad" --skip <your_username> [--threads 22] [--profiles 25]

Pace: 3 seconds between calls, no cap. Stops at the first 429. A 403 on a search
or thread is retried once; a second 403 stops. A single 403 on one profile is a
suspended or restricted account; two profiles in a row answering 403 stop.
"""

from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path
import re
import subprocess
import sys
import time

REPO = Path(__file__).resolve().parent.parent
SKIP = {"AutoModerator", "[deleted]"}


class Reader:
    def __init__(self, reader: Path) -> None:
        self.python = sys.executable
        self.scripts = reader / "scripts"
        self.calls = 0
        self.last_profile_403 = False

    def _call(self, args: list[str]) -> str:
        time.sleep(3)
        self.calls += 1
        result = subprocess.run([self.python, *args], capture_output=True, text=True, cwd=REPO, timeout=120)
        out = result.stdout + result.stderr
        if "HTTP 429" in out:
            raise SystemExit("429: Reddit is limiting this client; stop for at least an hour")
        return out

    def _run(self, args: list[str], profile: bool = False) -> str:
        out = self._call(args)
        if "HTTP 403" in out:
            if profile:
                if self.last_profile_403:
                    raise SystemExit("403 on two profiles in a row: possible block; stop for at least an hour")
                self.last_profile_403 = True
                return out
            print("403, retrying once", flush=True)
            out = self._call(args)
            if "HTTP 403" in out:
                raise SystemExit("second 403 in a row: possible block; stop for at least an hour")
        elif profile:
            self.last_profile_403 = False
        return out

    def search(self, sub: str, query: str) -> str:
        return self._run([str(self.scripts / "search_subreddit.py"), sub, query,
                          "--sort", "new", "--time", "all", "--limit", "25"])

    def thread(self, thread_id: str) -> str:
        return self._run([str(self.scripts / "read_post.py"), f"https://www.reddit.com/comments/{thread_id}/",
                          "--depth", "4", "--limit", "0"])

    def profile(self, name: str, reader: Path) -> str:
        return self._run(["-I", "scripts/read_profile.py", name, "--limit", "100", "--reader", str(reader)],
                         profile=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Find the people of a niche and where else they post.")
    parser.add_argument("subreddit", help="main subreddit of the niche, without r/")
    parser.add_argument("--query", action="append", required=True, help="search words, repeat the option")
    parser.add_argument("--match", required=True, help="regular expression (case-insensitive) a comment must match")
    parser.add_argument("--skip", action="append", default=[], help="username to ignore (yours), repeatable")
    parser.add_argument("--threads", type=int, default=22, help="threads to read (default 22)")
    parser.add_argument("--profiles", type=int, default=25, help="profiles to read (default 25)")
    parser.add_argument("--out", default=str(REPO / "private" / "data"), help="private output folder")
    parser.add_argument("--reader", default=str(Path.home() / "tools" / "reddit-reader"), help="reddit-reader folder")
    args = parser.parse_args()

    reader_dir = Path(args.reader).expanduser()
    reader = Reader(reader_dir)
    match = re.compile(args.match, re.I)
    skip = SKIP | set(args.skip)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y-%m-%d")

    threads: dict[str, str] = {}
    for query in args.query:
        for found in re.finditer(r"/comments/(\w+)/", reader.search(args.subreddit, query)):
            threads.setdefault(found.group(1), query)
        print(f"{query}: {len(threads)} threads so far", flush=True)

    score: collections.Counter[str] = collections.Counter()
    evidence: dict[str, list[str]] = collections.defaultdict(list)
    for thread_id in list(threads)[: args.threads]:
        text = reader.thread(thread_id)
        author = re.search(r"AUTHOR: u/([\w-]+)", text)
        title = re.search(r"TITLE: (.*)", text)
        if author and author.group(1) not in skip:
            score[author.group(1)] += 2
            evidence[author.group(1)].append(f"author of {thread_id}: {title.group(1)[:80] if title else ''}")
        for comment in re.finditer(r"u/([\w-]+): (.*)", text):
            name, words = comment.group(1), comment.group(2)
            if name not in skip and match.search(words):
                score[name] += 1
                evidence[name].append(f"{thread_id}: {words[:100]}")
    print(f"{len(score)} people found", flush=True)

    shared: collections.Counter[str] = collections.Counter()
    people = {}
    for name, _ in score.most_common(args.profiles):
        text = reader.profile(name, reader_dir)
        subs = collections.Counter(re.findall(r"\| r/(\w+) \|", text))
        shared.update(subs.keys())
        people[name] = {"profile": text.splitlines()[0] if text else "", "subs": subs.most_common(12),
                        "evidence": evidence[name]}

    result = {"subreddit": args.subreddit, "queries": args.query, "calls": reader.calls,
              "threads": threads, "people_found": score.most_common(), "profiles_read": people,
              "shared_subs": shared.most_common()}
    path = out / f"find-people-{args.subreddit}-{stamp}.json"
    path.write_text(json.dumps(result, indent=1))

    print(f"\n{reader.calls} calls; {len(people)} profiles read; saved to {path}")
    print("Subreddits shared by 2 or more people:")
    for sub, count in shared.most_common():
        if count >= 2:
            print(f"  r/{sub}: {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
