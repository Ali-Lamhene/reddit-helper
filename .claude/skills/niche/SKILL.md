---
name: niche
description: Explore a project's niche on Reddit - the phrases people use when they have the problem, the subreddits where they ask, where the project may be mentioned, recurring questions with their exact words, accounts to watch and competitors - into private/niches/<niche>.md. Use after init-reddit for each project, when a niche file is older than about a month, or when the person asks where to find users for a project.
---

# niche

Explore one niche at a time. Read the project's block in `profile.md` first. Template: `templates/niche.md`. Keep `reddit-reader` volume low: about ten calls for a full exploration, a couple of seconds apart.

## 1. Who, which problem, and the paths to them

With the person: who has the problem the project solves, and how they would describe it in their own words. Not the project's topic: the problem.

Then the personas, from the most direct to the most indirect, and the paths to reach them:

- Ask the person who they target and where they think these people are.
- Call the `marketing-advisor` agent for a fresh eye: give it the project block from `profile.md` (no personal data), the facts of the public site, and the personas and paths already known. Present its proposals to the person one at a time, saying how sure it was of each.
- Indirect paths are often the most direct: the people targeted also gather around the tools they use, their place, their hobby (e.g. the users of a local service in the communities of their city, or the players of a game in the communities of its streamers).
- Every path is checked in step 3 (tone and rules) before it is kept. A community whose members reject the topic goes to "To avoid", however close its audience is.

The strategy is the same everywhere: never direct promotion. In each community, share figures or information that interest that audience for their own sake, rare enough that people ask where they come from; then say honestly that it is the person's tool.

## 2. Problem phrases

List 5 to 10 phrases people type when they have the problem (e.g. for a budgeting app: "how do i stop overspending", "split bills with roommates", "track expenses without a spreadsheet"). Ask the person to add theirs.

## 3. Find the subreddits

- Start from the subs the person knows and the obvious ones for the topic.
- Search the problem phrases inside the most likely subs (`search_subreddit.py <sub> "<phrase>" --sort new --time year`), and in big general ones where people ask for advice. Threads that match point to subs nobody thought of.
- `reddit-reader` only searches inside one sub. For a wider net, a web search such as `site:reddit.com "<phrase>"` can reveal more subs.
- For each candidate sub, check: size, activity (`read_subreddit.py <sub> --sort new --limit 15`: are fresh posts getting answers?), tone, and whether threads asking the problem appear.

Sort them into the three groups of the niche file: where future users ask, where the project may be mentioned (dedicated slots only, see `private/self-promotion-slots.md`), and to avoid (hostile, spam, off-topic, ruled by competitors). Read `private/subreddits/` first; for each sub kept, get its rules (`reddit-advisor` or copy-paste of `https://old.reddit.com/r/<sub>/about/rules`) and save them in `private/subreddits/<sub>.md` with the date (template `templates/subreddit.md`).

## 4. Recurring questions

From the threads read, list the questions that come back, with the person's exact words, the link and the date, and which data or experience of the person answers them. This list is what the daily watch looks for.

## 5. Accounts to watch

Members who answer well and are listened to, and people who asked the question the project answers. They are never contacted cold; they show where the good discussions are. Note why each one matters, and whether they invited contact (their words, where, when): a private reply is possible only to someone who invited it on that topic, or who asks where the figures come from or looks for such a tool, with the affiliation disclosed.

## 6. Competitors

Builders of similar tools seen in the threads. Do not comment in their threads (it gives them reach) and never criticise them.

## 7. Cautions

Legal or reputational limits of the topic (regulated sectors such as gambling, finance or health; forbidden wording such as presenting something as income or guaranteed). Ask the person and note them.

## Writing

Show a short summary (subs kept per group, top questions) and ask for validation, then write `private/niches/<niche>.md` with today's date as "Last explored".
