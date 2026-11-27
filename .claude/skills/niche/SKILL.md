---
name: niche
description: Explore a project's niche on Reddit - the phrases people use when they have the problem, the subreddits where they ask, where the project may be mentioned, recurring questions with their exact words, accounts to watch and competitors - into ~/.reddit-helper/niches/<niche>.md. Use after init-reddit for each project, when a niche file is older than about a month, or when the person asks where to find users for a project.
---

# niche

Explore one niche at a time. Read the project's block in `profile.md` first. Template: `templates/niche.md`. Keep `reddit-reader` volume low: about ten calls for a full exploration, a couple of seconds apart.

## 1. Who and which problem

With the person: who has the problem the project solves, and how they would describe it in their own words. Not the project's topic: the problem.

## 2. Problem phrases

List 5 to 10 phrases people type when they have the problem (e.g. for a budgeting app: "how do i stop overspending", "split bills with roommates", "track expenses without a spreadsheet"). Ask the person to add theirs.

## 3. Find the subreddits

- Start from the subs the person knows and the obvious ones for the topic.
- Search the problem phrases inside the most likely subs (`search_subreddit.py <sub> "<phrase>" --sort new --time year`), and in big general ones where people ask for advice. Threads that match point to subs nobody thought of.
- `reddit-reader` only searches inside one sub. For a wider net, a web search such as `site:reddit.com "<phrase>"` can reveal more subs.
- For each candidate sub, check: size, activity (`read_subreddit.py <sub> --sort new --limit 15`: are fresh posts getting answers?), tone, and whether threads asking the problem appear.

Sort them into the three groups of the niche file: where future users ask, where the project may be mentioned (dedicated slots only, see `knowledge/subreddits/self-promotion-slots.md`), and to avoid (hostile, spam, off-topic, ruled by competitors). Read the shared base `knowledge/subreddits/` first; for each sub kept, get its rules (`reddit-advisor` or copy-paste of `https://old.reddit.com/r/<sub>/about/rules`) and save them in the shared base with the date.

## 4. Recurring questions

From the threads read, list the questions that come back, with the person's exact words, the link and the date, and which data or experience of the person answers them. This list is what the daily watch looks for.

## 5. Accounts to watch

Members who answer well and are listened to, and people who asked the question the project answers. They are never contacted cold; they show where the good discussions are. Note why each one matters.

## 6. Competitors

Builders of similar tools seen in the threads. Do not comment in their threads (it gives them reach) and never criticise them.

## 7. Cautions

Legal or reputational limits of the topic (regulated sectors such as gambling, finance or health; forbidden wording such as presenting something as income or guaranteed). Ask the person and note them.

## Writing

Show a short summary (subs kept per group, top questions) and ask for validation, then write `~/.reddit-helper/niches/<niche>.md` with today's date as "Last explored".
