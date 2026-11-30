---
name: new-project
description: Add a project to make known - what it does and for whom, its stage, what can honestly be said, the real data the person holds or could measure, limits specific to it, and its niche name - into private/profile.md, then hand over to the niche skill. Use when the person writes "new-project" or "nouveau projet", mentions a project that is not in profile.md, or from init-reddit step 2 for each project.
---

# new-project

Add one project at a time. Ask one question at a time, in the person's language, and wait for each answer. Never fill a field with a guess: an unknown stays blank or gets asked.

If `private/profile.md` does not exist, run `init-reddit` first (it calls this skill for each project).

## 1. What and for whom

What the project does in one sentence, and for whom. Ask "for whom" separately if the answer only gives the what.

## 2. Stage

Idea, building, beta, or live. Note the goal of the moment (first users, beta testers, feedback, sales).

## 3. What can honestly be said

Facts only. If the project has a public site, offer to read it (with the person's permission) and summarise the facts found; ask about anything unclear or contradictory (e.g. a header that says one thing and the person's posts another). Never write a claim the person has not confirmed or the site does not state.

## 4. What answers the users' problem

Explain why it matters in two lines: on Reddit, answering someone's real problem with something useful works far better than any pitch. Figures are only one way, not a general rule: depending on the project it can be real data, first-hand experience, a lesson learned, or a free resource that solves the problem (e.g. a free learning app for people asking how to learn a script). Ask which fits this project; do not push for figures when the project's value is elsewhere.

- Ask what they already have (figures, measurements, lessons learned, the problems people bring that the project solves) and what they already posted. If they give a link to a past post or comment, read it so ideas do not repeat what is published.
- If figures fit the project and they have little, offer ideas of measurements they could make with what the project already collects. Say how many ideas there are, then give them one at a time; for each, say which question of the target users it would answer. Keep the ones they accept.
- Ask whether they use the product themselves (as a user, not as the builder). If not, note it: never imply they do. Prepare with them an honest answer for "do you use it yourself?" that respects their personal limits.

## 5. Limits specific to this project

What must never be said about it: a partner's or mentor's method, a client, figures under confidentiality, the fact they do not use it themselves, anything tied to their personal limits. Add them to "Personal limits" in `profile.md` too.

## 6. Niche name

Short, kebab-case. Offer the project's name or a topic name, and let them choose.

## Writing

Show the project block in a few lines and ask for validation. Then add it under "Projects" in `private/profile.md` (from the block in `templates/profile.md`), with the niche file path `niches/<niche>.md`. If it is the person's only project, set it as the priority niche in `state.md`.

## Next

Offer to explore the niche now (`niche` skill). If the project mentions a subreddit new to the person, the main agent consults `reddit-advisor` before any comment there.
