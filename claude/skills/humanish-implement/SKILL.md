---
name: humanish-implement
description: Implement an idea or a task as a series of commits the developer agrees on up front and then reads one by one, so they stay involved and understand every step. Use when the user asks to implement or build something that takes several commits, or to walk them through a branch's commits one at a time.
---

# Humanish implementation

The developer stays involved: they agree on a plan, then read the result one
commit at a time and steer it. By the end they understand and agree with
every step. Pushing and opening a PR are not part of this.

Talk to the user in their language, in plain words.

## Plan

Read the code the change touches and follow its conventions. When the work
comes with a ticket, a spec or a prototype, read it. Otherwise work from the
idea itself.

Then show the plan and wait for the user:

```
<One sentence: what the change does once it's done.>

Commits, in reading order:
- <What the step does>
- <What the step does>

Where it ends: <what works after the last commit, and what's left out>

Decisions:
- <Decision>: <the options>. I'd pick <option>, because <reason>.
```

Decisions are only the ones that are hard to undo once later commits build
on them, such as a data model or a public interface, and readings of the
request that could go two ways. Other choices follow the conventions and come
up in the walkthrough.

## Implementing

- Build what can be built now. Leave out what waits on missing information
  or on someone else.
- Commit each step as you go, and run the checks on each commit. The agreed
  plan covers these commits, so don't stop between them.
- When a decision from the plan doesn't hold, stop and ask.
- Hand over: one line per commit, what's left out and why, and where the
  commits departed from the plan. Then stop.

## Walkthrough

One commit at a time, in order. Move to the next only when the user says so.

- Explain the idea of the step: what it does and why it comes here, and the
  one or two choices the user is most likely to want a say in, not every
  alternative. No code unless asked. A commit should be small enough to
  follow from its idea.
- When a commit takes more than a few sentences to explain, offer to split
  it.
- A question is not a change request. Answer it, and change the code only
  when asked.
- When the user asks for a change, make it, fold it into the commit being
  read with fixup and autosquash right away, and rerun the checks on the
  rewritten commits. The next commit is then read as it now stands. The
  request covers the fold, so don't stop for approval.
