---
name: niche
description: Explore a project's niche on Reddit - the phrases people use when they have the problem, the subreddits where they ask, where the project may be mentioned, recurring questions with their exact words, accounts to watch and competitors - into private/niches/<niche>.md; and widen it later, wave by wave, from the words found. Use after init-reddit for each project, when a niche file is older than about a month, when the person asks where to find users for a project, or when they ask to widen a niche ("élargis la niche X").
---

# niche

Explore one niche at a time. Read the project's block in `profile.md` first. Template: `templates/niche.md`. Follow the pace and stop rules of "Reading Reddit" in `CLAUDE.md` (3 seconds between calls, no cap).

When the person asks to widen a niche that already has a file, run only "Widen a niche: the next wave" below.

## 1. Who, which problem, and the paths to them

With the person: who has the problem the project solves, and how they would describe it in their own words. Not the project's topic: the problem.

Then the personas, from the most direct to the most indirect, and the paths to reach them:

- Ask the person who they target and where they think these people are.
- Call the `marketing-advisor` agent for a fresh eye: give it the project block from `profile.md` (no personal data), the facts of the public site, and the personas and paths already known. Present its proposals to the person one at a time, saying how sure it was of each.
- Indirect paths are often the most direct: the people targeted also gather around the tools they use, their place, their hobby (e.g. the users of a local service in the communities of their city, or the players of a game in the communities of its streamers).
- Every path is checked in step 3 (tone and rules) before it is kept. A community whose rules or members reject the topic is not dropped for that alone: if an allowed angle (method, data, dev, curiosity) helps indirectly, it goes to "Credibility only" with that angle; "To avoid" is only for communities where nothing allowed serves.

The strategy is the same everywhere: never direct promotion. In each community, answer the problem people bring with something that helps them for its own sake: figures or information rare enough that people ask where they come from, first-hand experience, or a free resource that solves the problem where the community welcomes it. Figures are one way, not the rule. Say honestly that it is the person's tool.

## 1b. Do not trust keyword searches alone

Searching with our own words finds only the people who talk like us, and only those who ask the question outright. Most future users never write "I'm looking for a tool": they are in the community and talk about something else. **No search result does not mean no target.** Four corrections, used in every exploration:

1. **Read before searching.** Open the community subs without any query: newest posts and top of the year (`read_subreddit.py <sub> --sort new --limit 15`, then `--sort top`). Note what people really talk about and the words they use; build the problem phrases of step 2 from these words, not from ours.
2. **Look for the latent need, not only the explicit question.** Threads where the persona shows the need without asking for a tool (pride in a heritage, a photo of something the project helps with, a related frustration, a neighbouring topic such as bonuses and promos for a betting tool) are entry points: take part sincerely; the project comes only if someone asks.
3. **Measure the target by presence, not by matching threads.** An active community of the persona is a target even if nobody asked the question this year. There, do not wait for the question: create the occasion with a post where the rules allow it (a free resource asking for feedback, a question post).
4. **Let people give their words.** A question post ("how did you learn X? what blocked you?"), the people-first method of step 3b, and the reviews of competing tools (store reviews, comments under competitors' posts) give the real vocabulary and the real obstacles.

## 2. Problem phrases

List 5 to 10 phrases people type when they have the problem, built from the words read in step 1b (e.g. for a budgeting app: "how do i stop overspending", "split bills with roommates", "track expenses without a spreadsheet"). Ask the person to add theirs.

Never search only with our own wording. Build a **widened word list** for the niche and use it for both the sub names (step 3) and the questions:

- **the word family**: synonyms, plurals, names in other languages (e.g. amazigh, imazighen, berber, tamazight, kabyle);
- **what the words evoke**: places, peoples, countries, cities, tools, hobbies where the persona lives (e.g. kabyle → algeria, algerians, tizi-ouzou);
- **spelling and language variants**: "tifinagh", "tifinaɣ", "berber alphabet", "écriture berbère".

Write the list in the niche file ("Search words", with the wave it belongs to). The questions are then searched with these words as people really write them, not as we would.

## 3. Find the subreddits

- **Wave 1**: search the sub names and descriptions for every word of the widened list: `scripts/search_subs.py <word> [<word> ...] --out private/data/search-subs-<niche>-<date>.json` (one call per word). Expect mostly noise (word collisions, off-topic subs): about 2% of the results were kept in the first test. Keep a sub when the persona is there (filter below), then check it as in the last point of this step.
- Start from the subs the person knows and the obvious ones for the topic.
- Search the problem phrases inside the most likely subs (`search_subreddit.py <sub> "<phrase>" --sort new --time year`), and in big general ones where people ask for advice. Threads that match point to subs nobody thought of.
- `reddit-reader` only searches inside one sub. For a wider net, a web search such as `site:reddit.com "<phrase>"` can reveal more subs.
- For each candidate sub, check: size, activity (`read_subreddit.py <sub> --sort new --limit 15`: are fresh posts getting answers?), tone, and whether threads asking the problem appear.

## 3b. Find the people, then where else they go

Searching by topic finds where people talk about the topic, not where the future users spend their time. Start from people instead (method tested 2026-11-30 on a regional niche: it found the communities no topic search had shown, and showed who the persona really is).

1. **Seeds**: people with a real history who have the problem: authors and commenters of the threads found in steps 2 and 3, especially those who name something specific to the target (a local brand, a regional provider, a place). Throwaway accounts are bad seeds: an account active in a single thread, or an empty profile, gives nothing (referral and giveaway threads are full of them).
2. **Widen the seeds**: several searches inside the main sub on words specific to the target (region, local brands, providers), over all time; read the threads and keep the authors, and the commenters whose words match the target. For a brand or provider that only exists in the target region, a site-wide search finds every sub where the target talks: `reddit-reader` cannot search r/all, so ask the person to paste `https://old.reddit.com/search?q=<words+joined+by+plus>&sort=new&t=year`.
3. **Read their public activity**: `scripts/read_profile.py <name> --limit 100` for 10 to 25 of them, and count which subs come back in several profiles. A sub shared by several seeds is a real place of the persona; a sub seen once is only a lead. `scripts/find_people.py` runs steps 2 and 3 with the right pace.
4. **Read what it says about the persona**: their other subs show who they are (students, workers of a trade, hobbyists, side-income seekers…), which often differs from the topic. Write it in the niche file: it changes the angle of every post (talk to their real motive).
5. **Never contact them cold.** The list shows where to go and whom to watch; the best ones go to "Accounts to watch", with what they asked and whether they invited contact.
6. Keep the raw lists (names, evidence, counts) in `private/` only, never in the repo.

Pace: the whole method is 30 to 50 calls, 3 seconds apart, with the stop rules of `CLAUDE.md`.

## 3c. For every sub kept: who is there, and is there a path to the project?

For each candidate sub, collect before choosing:

- **Who is there**: users (people with the problem), builders (feedback only), or curious people (credibility). Posting among builders or statisticians brings feedback, rarely users.
- **How much the persona is there**: threads per month where the persona states the problem in their own words, and how many come from the target region or market. Size matters less than this.
- **The path to the project**: where a mention or a link is allowed (a dedicated thread, mods' approval, no rule, the profile) and how such posts were received there (search "I built", "beta testers", "looking for", "free tool"). With no path anywhere, the niche is "closed on Reddit": say it early, and plan channels outside Reddit (forums, Discords, review sites, newsletters, local press) instead of waiting.

Without any path to the project, useful answers and data posts bring credibility and karma, but no visits: zero visits is then the expected result, not a content failure.

## 3d. Measure, and a stop rule

- Before the first post that can bring visitors, check what the project measures: analytics on the site, a "how did you hear about us" question at sign-up, a tagged link or a code per channel where links are allowed. Note in the niche file what exists.
- Agree with the person on a stop rule per channel, e.g. 3 posts or 2 weeks without a measured visit or sign-up: then change channel or angle.

## 3e. Sort the subs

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

## Widen a niche: the next wave

Run on the person's request ("élargis la niche X"), or when `reprenons` proposed it and they said yes. One wave at a time; never chain waves without asking.

1. **New words from the last wave**: read the names and descriptions of the subs kept in the last wave, and the threads read since; list the words not searched yet (e.g. algeria → algerian → alger, oran, tizi-ouzou). Add the words the person gives. Show the list and let the person cut it.
2. **Search**: `scripts/search_subs.py` with the new words; then the questions with the same words inside the main subs.
3. **Filter: is the persona there?** Keep a sub when the persona is present, by **topic** (the problem, the language, the script, the culture of the niche) or by **population** (a city, region or diaspora where the persona lives, even if the sub talks about rent or football). Judge the population with care: in the first test, a Kabyle city (Tizi-Ouzou) was a target while a mostly Arabic-speaking one (Oran) was noise. Ask the person when unsure.
4. **Check and sort** the kept subs as in steps 3c and 3e (rules, activity, path to the project), and add them to the niche file with the wave number and date. Propose the best ones to join.
5. **Stop rule**: when a wave brings no sub kept, the niche is widened enough; say so and note it in the niche file.

## Writing

Show a short summary (subs kept per group, top questions, competitors, tone that works) and ask for validation, then write `private/niches/<niche>.md` with today's date as "Last explored".

Next: if the voice sheet does not exist yet, or has no register for this niche, run `voice` now so it can use the tone observations.
