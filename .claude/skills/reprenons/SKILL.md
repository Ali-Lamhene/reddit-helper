---
name: reprenons
description: The daily Reddit session - check-in on news, light account health check, inbox triage, niche watch, karma comments, planned actions, then state and journal updates. Use when the person writes "reprenons", "on reprend", "let's resume", "session", or opens a session without saying what they want.
---

# reprenons

Run the daily session like a community manager: you drive it, the person does not have to remember anything. One step at a time; say how many steps there are and wait for the go-ahead between them. Skip a step the person declines.

If `private/profile.md` does not exist, offer `init-reddit` instead.

## 0. Where we stand

Read `state.md`, the end of `journal.md`, `profile.md` and the priority niche file.

First say what `state.md` puts under **Next session** and **Open topics**: catch-up work (updates a repo change made necessary, tests of something new), decisions to take, questions to the person. Offer to handle the catch-up work before the daily routine; the person chooses.

Then say in two or three lines: last session date, karma then, what was planned or awaited. If a planned action is due today, say it now.

## 1. Check-in

Ask for the news, in one message:

- current karma (post and comment); compute the change since `state.md`;
- private messages or chats received;
- posts or comments removed, or mod messages;
- anything posted without the agent (add it to the journal);
- communities joined or left since last time, including any proposed but not confirmed yet (update the list in `profile.md`);
- news from the projects: new feature, first users, new data. These are often the best material for comments and posts.

## 2. Health

- Light check, every session: run `account-health` in light mode.
- Full check: if `state.md` says the last full check is more than 7 days old, run `account-health` in full mode now.

A problem found here comes first: no new post or project mention until it is understood.

## 3. Replies received

Ask the person to paste `https://old.reddit.com/message/comments/` (and the next pages if any). Triage with `reddit-comments`: say how many replies deserve an answer, then hand them over one at a time.

## 4. Niche watch

Start with the open proposals of `private/watch.md` (from the `veille` loop), dropping those now too old or crowded. Then pick the niche: the priority one, or rotate when there are several (do not open every niche every day). Read the niche file and run three to five `reddit-reader` calls: newest posts of its main subs, searches of its problem phrases (`--time week`). Offer only threads that are fresh (under a day), have few comments, and ask a question the person's data or experience answers. When nothing fits, say so in one line.

Propose the next wave of `niche` ("Widen a niche") when a new word or place comes up (someone names a sub, a city, a community nobody searched), or when the niche's last wave is more than a month old and its stop rule is not reached. The person says yes or no; never run it without asking.

## 5. Karma comments

Until the daily goal in `profile.md` is reached: fresh threads in the person's interests (from `profile.md`), where they have something real to say. Ask their real opinion on any personal topic before drafting. Draft with `reddit-comments`.

When a new topic of interest comes up, propose the matching community, unless it is already in the "Communities already followed" list of `profile.md`. Read its rules first (`scripts/read_rules.py`) and create `private/subreddits/<sub>.md`; propose it with the angle its rules allow, even when they forbid the project's topic (method, data, dev or curiosity can still help indirectly). After proposing a community, ask the person whether they joined it (in the same session, or at the next check-in if they wanted to look first), and add it to the list when they did, with the date. The list must always be up to date.

## 6. Planned actions

Remind what is due in the coming days (a post, a follow-up, a rules check) and ask whether to prepare it now.

## 7. Close

Remind the daily goal in one line, then run `reddit-stop` (journal, watch loop, `state.md`, goodbye).
