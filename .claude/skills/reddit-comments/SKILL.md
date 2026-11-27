---
name: reddit-comments
description: Triage the replies a person received on Reddit and prepare comments for them to post - which replies deserve an answer, where to reply, the interaction so far, and a draft in their voice. Use when the person pastes their inbox, a thread or a feed, asks which replies to answer, asks for a comment, or wants a draft rewritten.
---

# reddit-comments

The person posts everything themselves; you prepare. Read `private/voice.md`, `profile.md` and the relevant niche file before any draft. The guardrails in `CLAUDE.md` apply to every draft.

## Getting the content

Read public threads with `reddit-reader` (see `CLAUDE.md`). The inbox and anything tied to the account need the person: ask them to paste `https://old.reddit.com/message/comments/`. Whenever you ask for a page, give the exact old.reddit link.

## Triage of replies

When the person pastes their inbox, check the journal for what was already answered. Keep only the replies worth answering: potential users, a direct question, high-traffic threads. Skip optional follow-ups, closed conversations and criticism with nothing to gain. Say how many deserve an answer and list the skipped ones in one line each with why.

## Before drafting

- Read the whole thread. Never repeat what someone already said; bring something new (a number, a first-hand experience, a precise detail).
- Reply under the comment your idea extends, not top-level by default.
- Ask the person's real opinion or experience on any topic you do not already know from their files. Never invent a taste, an event or a result.
- Pick the register in `voice.md` that fits the topic (humour, hobbies, tech, niche data, general…), keep the base, and adjust to the "Tone that works" of `private/subreddits/<sub>.md`. If the sub has none and it is the person's first comment there, note its tone first (`voice`, step 4). Say which register you used; the person can ask for another ("funnier", "more technical").
- Check the subreddit's rules in `private/subreddits/<sub>.md`. If they are missing, read them with `scripts/read_rules.py` (or `reddit-advisor`; copy-paste of `https://old.reddit.com/r/<sub>/about/rules` if it fails), then save them.
- Call `reddit-advisor` yourself when the draft mentions a project, or when it is the person's first comment in that subreddit.
- If a project would be mentioned: count project mentions over the last 7 days in `journal.md`; warn if the budget in `profile.md` is reached.

## Handing over a comment

One comment at a time, in the person's language, then wait. Always these four parts, in this order:

1. **Link**: the `https://redd.it/<id>` shortlink of the thread, alone on its line. The `<id>` is the part after `/comments/` in the URL, or the `shortlink` line of a pasted old.reddit page. Never guess it.
2. **Where to reply**: top-level, or "Reply" under which user's comment, with the first words of that comment; its position in the thread when it helps.
3. **The interaction**: numbered, in order, one line each: who said what, including the person's own earlier comment and every reply since. End with what the other person now needs or asked.
4. **The proposal**: the angle in one or two lines (what it adds that nobody said, why it helps), the draft in a code block ready to copy, in the subreddit's language, then a short translation if the person writes in another language. Add a warning when a rule, a sensitive topic or an unverified fact applies, and list facts the person must confirm before posting.

End with one question: adjust this draft, or move to the next one.

## After

When the person posts or rejects a draft, append it to `journal.md` (with the reason for a rejection) and, if they changed it, record the lesson and its register with the `voice` skill.
