---
name: account-health
description: Check that the person's Reddit account is not silently filtered, removed or shadowbanned, and that its profile reads well - a light check at every session and a full one each week. Use from reprenons, when a post or comment gets no reaction at all, when karma stops moving, or when the person asks whether their account is OK.
---

# account-health

An account can be held back without its owner knowing: the author always sees their own comments. Report a short verdict: "all good", or each problem with the action to take. Read `knowledge/reddit-codes.md` for the background.

## Light check (every session)

1. From `journal.md`, take the person's comments and posts of the last 3 days (at most 5).
2. Read each thread with `reddit-reader`, which reads Reddit logged out, like a stranger. If the comment is missing or shows `[removed]`, it was removed (AutoModerator or a mod).
3. Compare karma with `state.md`. Several days of activity with no change at all is a warning sign.
4. Record each outcome in the journal line (visible / removed).

If `reddit-reader` fails, ask the person to open the threads in a private window, logged out, and say whether their comments appear.

## Full check (weekly)

1. **Profile seen logged out**: run `scripts/read_profile.py <name> --limit 100` (anonymous session, like a stranger); its listing also feeds points 2, 4 and 5. If it fails, the person opens `https://old.reddit.com/user/<name>` in a private window. A 404, a "page not found" or an empty profile while they have activity points to a shadowban: explain Reddit's appeal form and stop all posting until it is solved.
2. **Removals**: list the removed items found this week, by subreddit. A sub that removes everything probably has an age or karma filter: note it in `private/subreddits/<sub>.md`.
3. **Thresholds**: account age and karma, total and per subreddit where it matters; which subs are still out of reach and when they might open.
4. **Profile as a moderator reads it**: share of comments mentioning a project, variety of communities, repeated anecdotes, negative comments worth deleting (a comment below zero hurts the profile more than it helps).
5. **Trend**: karma per week, which subs bring replies and which bring nothing; suggest dropping the latter.

Write the date of the full check in `state.md`.

## When something is wrong

Explain the likely cause in plain words, the fix (wait and participate, ask mods through modmail without presuming the reason, delete a bad comment, appeal a shadowban), and what to pause meanwhile. When a post or comment was removed, read the sub's current rules (`scripts/read_rules.py`) to point to the likely rule, without presuming: only the mods know, ask them. Call `reddit-advisor` when a subreddit's rules are involved.
