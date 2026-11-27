---
name: reddit-stop
description: Close a reddit-helper session - log what was posted, stop the veille loop if it runs, rewrite private/state.md with the open topics and what to do first next time, then invite the person to type /exit. Use when the person writes "reddit-stop", "stop", "on arrête", "fin de session", says they are leaving, and as the closing step of reprenons.
---

# reddit-stop

Close the session so the next one (`reprenons`) starts exactly where this one ended. Everything goes into `private/`, never into Claude's own memory: the person's data stays in their folder.

If `private/profile.md` does not exist, there is nothing to save: say so and stop.

## 1. Journal

Append to `journal.md` every comment and post of this session not logged yet, with outcomes known so far, and rejected drafts with their reason (format in the file). If you are not sure whether a draft was posted, ask before logging it.

## 2. Watch loop

If a `veille` loop runs in this session, stop it (delete its scheduled task, or end the dynamic loop). Leave the open proposals of `watch.md` in place: `reprenons` reads them next time.

## 3. State

Rewrite `state.md` (template `templates/state.md`), short:

- today's date as last session, karma if it was given;
- last full health check, priority niche, project mentions over the last 7 days (count them in `journal.md`);
- **Waiting for**: replies, messages or mod answers expected;
- **Planned**: dated actions (a post, a follow-up, a measurement, a rules check);
- **Open topics**: anything started this session and not finished (a draft in progress, a decision to take, a change to the repo, a question to the person), each in one line with where it stands;
- **Next session**: what to do first, in this order:
  1. catch-up work: updates a change to the repo made necessary (a niche or voice file made before a new step existed), and tests of anything new not tried yet (an agent, a script, a skill);
  2. dated actions due soon (from **Planned**);
  3. then the daily routine (`reprenons`).

  Name each catch-up item explicitly here, even if it is also in **Open topics**: `reprenons` announces this list first.

Keep what is still true from the previous `state.md`; drop what is done.

## 4. Goodbye

Say in three lines at most what was saved (journal entries added, loop stopped or not, the first thing for next time). Then: "tout est noté, tu peux taper `/exit`" (in the person's language). A skill cannot run `/exit` itself.
