---
name: voice
description: Build or update the person's voice sheet (~/.reddit-helper/voice.md) - from their past Reddit comments for an existing account, or by exploring a tone with them for a new one - and record what each edit or rejected draft teaches. Use after init-reddit, when the person says drafts don't sound like them, or when they change a draft before posting.
---

# voice

The voice sheet is what makes drafts sound like the person and not like an AI. Read it before every draft. Template: `templates/voice.md`.

## Existing account

1. `reddit-reader` cannot read profiles. Ask the person to open `https://old.reddit.com/user/<name>/comments/` and paste the page (Ctrl+A, Ctrl+C), then the next page if they have few recent comments. Aim for 30 to 50 comments.
2. Describe what you see: usual length, case and punctuation, emoji, slang, register, humour, openers and closers, language. Keep 3 to 5 real comments as examples, copied as they are.
3. Show the summary and ask if it rings true. Adjust, then write `voice.md`.

## New account (or too few comments)

1. Pick 2 or 3 real, fresh threads in the person's interests (from `profile.md`), with `reddit-reader` or by asking them to paste a thread.
2. For one thread at a time, ask first what they really think about it. Then offer 3 short versions of the same reply: plain, relaxed, funny. They pick one and change what they want.
3. After the 2 or 3 threads, write the voice sheet from their choices and edits. Their edited versions become the examples.

## Learning from edits

Whenever the person posts a draft changed, or rejects one:

- ask what they changed if they did not paste the final text;
- note the change and the lesson under "Learned from edits", newest first (e.g. "removed the final question: too salesy");
- when the same lesson comes back, move it into "Traits" or "Never".

## Defaults until the sheet exists

Short, plain words, no lists, no headings, no emoji, no links, nothing the person has not done or thought. Readers spot AI-written comments.
