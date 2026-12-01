---
name: veille
description: One pass of the daytime Reddit watch - reads a few subreddits (fast ones sorted rising, slow ones in rotation, plus the priority niche), keeps only fresh threads where the person has something real to say, lists them in private/watch.md and notifies the person. Use when the person writes "veille" or "watch", and as the body of a loop such as `/loop 30m /veille`. Never drafts or posts on its own.
---

# veille

One pass per run. It looks and lists; it never drafts without the person, and the person posts. Template: `templates/watch.md`.

If `private/profile.md` does not exist, offer `init-reddit` instead and stop.

## 0. Pace

Read "Watch" under "Pace" in `profile.md`. If the interval or the number of calls per pass is blank, ask the person (suggest every 30 minutes, 5 calls per pass), write the answer there, and tell them how to start the loop (`/loop <interval> /veille`) and stop it.

## 1. Block check

Read `private/watch.md` (create it from the template if missing). If "Blocked until" is in the future, say so in one line and stop the pass: no call.

## 2. Pick the subs for this pass

From the "Rotation" section of `watch.md` and the lists in `profile.md` (communities already followed, interests) and the priority niche file:

- **Fast subs** (their 15 newest posts span under an hour, e.g. AskReddit): read with `--sort rising`.
- **Slow subs** (15 newest posts span several hours or more): read with `--sort new`, in rotation; the least recently read first.
- At least one call per pass goes to the priority niche (its main subs, or a search of one of its problem phrases with `--time day`), in rotation.
- Default split for 5 calls: 2 fast, 3 slow (one of them the niche). Scale it to the number of calls set in the profile.
- A sub not classified yet is read with `--sort new` once, and classified from the time span of its posts.
- Never include a sub listed under "To avoid" in a niche file. A sub under "Credibility only" is read like any other, for its allowed angle only.

## 3. Read

Follow the rules of `CLAUDE.md` for `reddit-reader`: 3 seconds between calls, never re-read a thread already read in the last hour. At a 429, at a second 403 in a row (a first 403 is retried once), or two other failures in a row: stop the pass, set "Blocked until" to one hour later, say so in one line.

## 4. Keep only what deserves a comment

A thread is kept only if all of these hold:

- fresh: under 2 hours old (a "rising" thread under 4 hours);
- not crowded: few comments (under about 20; under about 50 for a rising thread in a big sub);
- not already in "Seen" in `watch.md`, and the person has not already commented there (check `journal.md`);
- the person has something real to say, from `profile.md` (interests, real data, experience) or a niche file (a recurring question their data, experience or project answers);
- nothing in the personal limits or the niche cautions forbids it;
- the comment the person could write breaks none of the sub's rules. If `private/subreddits/<sub>.md` is missing, read the rules once with `scripts/read_rules.py` (it counts as a call of the pass) and create the file. A rule that forbids the project's topic does not rule out the sub: keep the thread when an allowed angle fits (method, data, dev, curiosity), and say which angle.

Add every thread read, kept or not, to "Seen" with the date (drop entries older than 3 days).

## 5. Report

- Append each kept thread to "Proposals" in `watch.md`: time, sub, title, link, age and comments, why it fits (interest, data, or recurring question), and "niche" or "karma".
- If at least one thread was kept: one short message (and a push notification if the tool is available) with the count and the best one. If none: one line, or nothing at all inside a loop.
- Never draft here. When the person picks a proposal, hand over to `reddit-comments` (and `reddit-advisor` for a first comment in a new sub or any project mention).
- If a kept thread suggests a new community the person does not follow, mention it once and ask later whether they joined it (see `reprenons`).

## 6. Update the rotation

Write in "Rotation" the time each sub was last read, and its class (fast or slow).
