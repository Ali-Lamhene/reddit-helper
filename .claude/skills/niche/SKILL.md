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
- Every path is checked in step 3 (tone and rules) before it is kept. A community whose rules or members reject the topic is not dropped for that alone: if an allowed angle (method, data, dev, curiosity) helps indirectly, it goes to "Credibility only" with that angle; "To avoid" is only for communities where nothing allowed serves.

The strategy is the same everywhere: never direct promotion. In each community, share figures or information that interest that audience for their own sake, rare enough that people ask where they come from; then say honestly that it is the person's tool.

## 2. Problem phrases

List 5 to 10 phrases people type when they have the problem (e.g. for a budgeting app: "how do i stop overspending", "split bills with roommates", "track expenses without a spreadsheet"). Ask the person to add theirs.

## 3. Find the subreddits

- Start from the subs the person knows and the obvious ones for the topic.
- Search the problem phrases inside the most likely subs (`search_subreddit.py <sub> "<phrase>" --sort new --time year`), and in big general ones where people ask for advice. Threads that match point to subs nobody thought of.
- `reddit-reader` only searches inside one sub. For a wider net, a web search such as `site:reddit.com "<phrase>"` can reveal more subs.
- For each candidate sub, check: size, activity (`read_subreddit.py <sub> --sort new --limit 15`: are fresh posts getting answers?), tone, and whether threads asking the problem appear.

Sort them into the four groups of the niche file: where future users ask, credibility only (the topic is not welcome but an allowed angle helps), where the project may be mentioned (dedicated slots only, see `private/self-promotion-slots.md`), and to avoid (nothing allowed serves: dead, spam, ruled by competitors, hostile to every angle). Read `private/subreddits/` first; for each sub kept, get its rules (`scripts/read_rules.py`, or `reddit-advisor`, or copy-paste of `https://old.reddit.com/r/<sub>/about/rules` if the script fails) and save them in `private/subreddits/<sub>.md` with the date (template `templates/subreddit.md`).

## 4. Recurring questions

From the threads read, list the questions that come back, with the person's exact words, the link and the date, and which data or experience of the person answers them. This list is what the daily watch looks for.

## 5. Accounts to watch

Members who answer well and are listened to, and people who asked the question the project answers. They are never contacted cold; they show where the good discussions are. Note why each one matters, and whether they invited contact (their words, where, when): a private reply is possible only to someone who invited it on that topic, or who asks where the figures come from or looks for such a tool, with the affiliation disclosed.

## 6. Competitors and how the niche writes

- Start from the competitors proposed by `marketing-advisor` (marked "to check") and the builders and tools seen in the threads. Check each name with one search in the main sub of the niche; keep only those really talked about.
- Look for the **direct competitors on the project's own market** too (same region, language, platforms or providers), not only the big general tools: a web search such as "<what the project does> <its market>" and the threads of that market point to them.
- **Differentiation table**: for the direct competitors and the main general ones, check on each tool's own site (pricing page, coverage list, FAQ) what the targeted users compare: coverage of what the project covers, price, free tier or trial, platforms, main features. Give each fact its source and date; mark "unverified" what does not come from the tool's own site, and "unknown" rather than guess. Several tools can be researched in parallel by subagents (web only, no Reddit). Keep the table in `private/niches/<niche>-competitors.md`, and the differentiators it reveals (what only the project does, verified) in the niche file.
- For each one: what people say about it, good and bad (the gaps are often the project's best angle), and **how its builders write on Reddit** when they do: length, tone, how they disclose ("full disclosure i'm building…"), what got upvoted or downvoted.
- **How the niche writes**: for the two or three main subs, read the top posts of the week (`read_subreddit.py <sub> --sort top --limit 5`) and the comments of one of them (`read_post.py`). Note what the most upvoted comments share: length, data or anecdote, jargon, humour, openers. Write it under "Tone that works" in `private/subreddits/<sub>.md`.
- These observations feed the `voice` skill, which comes after this one: it proposes them to the person as tones to choose from for the niche. Inspiration only, never copied.
- Do not comment in competitors' threads (it gives them reach) and never criticise them.

## 7. Cautions

Legal or reputational limits of the topic (regulated sectors such as gambling, finance or health; forbidden wording such as presenting something as income or guaranteed). Ask the person and note them.

## Writing

Show a short summary (subs kept per group, top questions, competitors, tone that works) and ask for validation, then write `private/niches/<niche>.md` with today's date as "Last explored".

Next: if the voice sheet does not exist yet, or has no register for this niche, run `voice` now so it can use the tone observations.
