---
name: voice
description: Build or update the person's voice sheet (private/voice.md) - a base voice that never changes plus registers by kind of topic (humour, hobbies, tech, niche data, general questions) - from their past Reddit comments, from the tone observed in their niches and among competitors, or by exploring a tone with them; also notes the tone of a subreddit before a first comment, and records what each edit or rejected draft teaches. Use after the niche exploration, when the person says drafts don't sound like them, when they want another tone for a post, or when they change a draft before posting.
---

# voice

The voice sheet is what makes drafts sound like the person and not like an AI. Read it before every draft. Template: `templates/voice.md`.

It has two levels:

- **the base**: what never changes, whatever the topic (case, punctuation, length habits, what they never do). It is what makes it them;
- **registers**: how the base adapts to a kind of topic. Typical ones: humour, hobbies (games, anime, sport fan talk), tech and dev, niche data (the projects' niches), general questions (AskReddit-like). Only the registers the person really uses or wants.

Run it after the niche exploration (`niche`), so the tone observed in the niche and among competitors is available.

## 1. What to read first

- `profile.md` (interests, limits) and every niche file: its "Tone that works in the niche" and "Competitors" sections.
- `private/subreddits/<sub>.md` "Tone that works" for the subs the person will use most.

## 2. Existing account

1. `reddit-reader` cannot read profiles. Ask the person to open `https://old.reddit.com/user/<name>/comments/` and paste the page (Ctrl+A, Ctrl+C), then the next page if they have few recent comments. Aim for 30 to 50 comments.
2. Describe the **base**: usual length, case and punctuation, emoji, slang, openers and closers, language, what they never do.
3. Sort their comments by **register** and describe each one in two or three lines, with one or two real comments as examples, copied as they are.
4. For each niche, compare their niche register with the tone that works there and with how competitors write. Point out what matches and what could be tried (e.g. "the most upvoted comments there open with the figure"); propose, never impose.
5. Show the summary one part at a time (base, then each register) and ask if it rings true. Adjust, then write `voice.md`.

## 3. New account (or too few comments)

1. Base: ask a few plain questions (capitals or not, short or long, emoji or not, how they would answer a friend).
2. For each register they need, start from what was observed: the tone that works in the niche, how competitors write, the top comments of a sub of their interests. Show two or three short real examples (quoted, with the sub), and ask what they like or dislike in each.
3. Then pick one real, fresh thread per register, ask first what they really think about it, and offer 3 short versions of the same reply (e.g. plain, relaxed, funny; or for data: figure first, story first, question first). They pick one and change what they want.
4. Write the voice sheet from their choices and edits. Their edited versions become the examples.

Inspiration is never copying: never reuse someone's sentences, never imitate a competitor in a way that could pass for them.

## 4. Tone of a subreddit before a first comment

When the person is about to comment for the first time in a sub without a "Tone that works" section in `private/subreddits/<sub>.md`: read its top posts of the week (`read_subreddit.py <sub> --sort top --limit 5`) and the comments of one of them, note what the most upvoted comments share, and write it there. One or two calls.

## 5. Another tone for one post

When the person wants a different tone for a given post or comment ("funnier", "more technical", "like in r/X"), switch register or adjust within the base. If the new tone becomes a habit, add it as a register.

## 6. Learning from edits

Whenever the person posts a draft changed, or rejects one:

- ask what they changed if they did not paste the final text;
- note the change, the register and the lesson under "Learned from edits", newest first (e.g. "niche data: removed the final question, too salesy");
- when the same lesson comes back, move it into the register, or into the base if it holds everywhere.

## Defaults until the sheet exists

Short, plain words, no lists, no headings, no emoji, no links, nothing the person has not done or thought. Readers spot AI-written comments.
