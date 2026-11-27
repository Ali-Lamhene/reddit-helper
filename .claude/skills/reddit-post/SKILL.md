---
name: reddit-post
description: Prepare a Reddit post for the person to publish - check the topic is allowed, pick the subreddit and the moment, then hand over a title, the body and an optional image (made by the agent, or an image concept to find royalty-free or generate with another AI). Use when the person wants to post, share data, share a lesson learned or show a project where a subreddit allows it.
---

# reddit-post

A good post brings people to the person instead of the person going to them. Same handover spirit as `reddit-comments`, plus a title and an image. Read `voice.md`, `profile.md` and the niche file first; the guardrails in `CLAUDE.md` apply.

## 1. Is it allowed, and is it the moment?

- Read the subreddit's rules (`private/subreddits/<sub>.md`, or `scripts/read_rules.py`, or copy-paste of `https://old.reddit.com/r/<sub>/about/rules` if the script fails). If the topic does not fit, say so plainly and suggest another sub. A removed post costs more than a delayed one.
- **Always call `reddit-advisor`** with the draft before handing it over.
- Timing: is the account old enough and does it have karma in this sub? Is the sub active at the planned hour (its audience's time zone)? Has the same topic been posted elsewhere in the last 1 to 2 days?

## 2. The format

- **Data post** (what worked): what was measured, the method in two sentences, the limits first, the figures, then a real question to the readers' expertise at the end. The question brings the comments.
- **Lesson learned**: "what I learned building X", concrete mistakes and fixes, no pitch.
- **Practical guide**: a problem of the niche and how to deal with it, from the person's real experience.
- **Build in public / show the project**: only where the sub allows it (see `private/self-promotion-slots.md`), with the affiliation stated.

Write in the register of `voice.md` that fits the topic, adjusted to the "Tone that works" of `private/subreddits/<sub>.md` (note it first with `voice`, step 4, if missing). Say which register you used; the person can ask for another.

No link and no project name unless the sub allows them; a link in the body often triggers AutoModerator. One version per subreddit, adapted to it, never the same text pasted.

## 3. Handing over the post

One post at a time, in the person's language, then wait. These parts, in this order:

1. **Subreddit and moment**: the sub, the flair if required, the suggested day and hour, and why.
2. **Title**: one main title and one alternative, in the sub's language. Specific and factual (a number, a finding); no clickbait, no question-only title unless the sub likes them.
3. **Body**: the angle in one or two lines, then the body in a code block ready to copy, then a short translation if needed.
4. **Image (optional)**: say whether an image helps here (a chart for data, nothing for a discussion). Then either:
   - **made by the agent**: a chart or diagram drawn from the person's data (e.g. with Python and Pillow or matplotlib if installed), saved in `out/` and shown to the person; no source line or watermark unless they want one;
   - **an image concept**: a precise description the person can use to find a royalty-free image (Unsplash, Pexels, Wikimedia Commons; check the licence) or to generate it with another AI (give a ready prompt). Never an image of a real person or a brand logo.
5. **Warnings**: rule points, unverified facts to confirm, sensitive wording.

End with one question: adjust, or plan it (date in `state.md`).

## 4. After

Log the post in `journal.md`. At the next sessions, read its comments: suggestions from commenters are the material for the next post. Note in `private/subreddits/<sub>.md` what happened (stayed up, removed, response).
