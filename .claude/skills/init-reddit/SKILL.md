---
name: init-reddit
description: First setup of a person in reddit-helper - their Reddit account (existing or new), the projects to make known, real data they hold, interests outside the projects, personal limits and pace - written to private/. Use when the person writes "init-reddit", when private/profile.md does not exist, or when they want to redo their setup. Not Claude Code's /init.
---

# init-reddit

Set up a new person. Ask one question at a time, in their language, and wait for each answer. Never fill a field with a guess: an unknown stays blank or gets asked.

## 0. Welcome

In three or four lines: what reddit-helper does (prepares, advises, keeps the history; the person posts), that their data stays in `private/` on their machine, and the guardrails in one sentence each (they post, nothing invented, no votes between friends). Say how many steps the setup has (six, then a summary) and start.

If `private/profile.md` exists, ask whether to redo the setup or only update one part.

## 1. The account

- Existing or new?
- **Existing**: username, roughly when it was created, active or dormant, current karma (post and comment). Note it for the `voice` skill, which will read past comments.
- **New, or about to be created**: advise a personal-sounding username, never the project's name (a brand account is distrusted and cannot take part in other communities naturally). Tell them a new account will be filtered in many subs for a few weeks; the first weeks are for ordinary participation.
- One account only: warn that running several accounts that interact is forbidden (sockpuppets).
- **Existing account, communities already followed**: ask them to paste `https://old.reddit.com/subreddits/mine/` (Ctrl+A, Ctrl+C). Store the list in `profile.md`, split into "close to a project" and "other". The agent never proposes a followed community as a new one.

## 2. The projects

For each project to make known, one at a time, follow steps 1 to 6 of the `new-project` skill (what and for whom, stage, honest facts, real data, limits specific to the project, niche name). Keep the answers for the summary: `profile.md` is written at the end of the setup, not by `new-project` here.

Ask whether there is another project; stop when they say no. A project added later goes through `new-project` alone.

## 3. Interests outside the projects

What they really follow and could talk about every day (sport, games, tech, hobbies, big general subs). These communities build karma and make the profile a real person's. Never suggest interests they did not name.

## 4. Personal limits

What they never want said or visible: where they live, their job, their name, a topic. Explain that the agent will never volunteer those, and that not volunteering them is not dishonest.

## 5. Pace

- How many comments a day they aim for (suggest 3 to 5 to start; more once it is a habit);
- how much time per session;
- which days.

Set the promotion budget (default: at most 2 project mentions over 7 days, all niches together) and explain it in one line: a profile that mentions its projects too often reads as an ad.

## 6. Reading Reddit

Check that `reddit-reader` works: run `~/tools/reddit-reader/.venv/bin/python ~/tools/reddit-reader/scripts/read_subreddit.py AskReddit --sort new --limit 1`. If it is missing, offer `./scripts/install-reddit-reader.sh`. If it fails, say the agent will work by copy-paste and show how (old.reddit link, Ctrl+A, Ctrl+C, paste).

## Summary and writing

Show a short summary of the profile and ask for validation. Only then create `private/` with:

- `profile.md` from `templates/profile.md`;
- `state.md` from `templates/state.md` (last session today, karma from step 1, priority niche = the first project's);
- `journal.md` from `templates/journal.md`;
- empty folders `niches/` and `subreddits/`.

## Next steps

Say what comes next, in this order, one at a time:

1. the voice sheet (`voice` skill), now if they have time;
2. the niche exploration of each project (`niche` skill);
3. then, every day, "reprenons".

Mention the `reddit-advisor` agent once: they can ask it anything ("can I post this in r/X?", "why was my comment removed?"), and the main agent consults it on its own before every post and every project mention.
