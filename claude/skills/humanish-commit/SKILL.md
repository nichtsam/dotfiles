---
name: humanish-commit
description: Shape commits and write their messages so a reviewer can read a branch commit by commit. Use when proposing or writing a commit message, committing, deciding what goes into which commit, splitting or merging commits, folding a change back into an earlier commit with fixup or amend, or rewording a commit the user found unclear.
---

# Humanish commits

## Shaping commits

A commit is one step a reader can follow on its own, and the commits read in
order are an easy way into the change. Reading order decides the cut, not
whether each commit could run on its own.

- What a step uses comes before it, as its own commit: a refactor that
  makes room, a dependency upgrade, a client for an external service.
- What a reader can't follow on its own goes into the step it belongs to: a
  test with the behavior it tests, a later fix or addition with the
  unpushed or unmerged commit of its step (see Revising), two halves that
  only make sense together.

## Subject

Follow the subject format in the repo's recent `git log`, e.g.
`type(scope): …`. When the log spells a scope two ways, use the spelling of
the most recent commits on the same paths.

- Say what the commit does to the code, not what the feature does at
  runtime: `add endpoint for deleting a user`, not `delete a user`.
- Name an operation by what it actually does, not by the ticket's flow. An
  endpoint that deletes an order is about deleting an order, even when the
  ticket calls it canceling a pending order.

## Body

Write a body only when the diff leaves the reader a question. Answer that
question in one short paragraph, with as few sentences as carry it. One is
often enough.

- After a fix, "what was wrong?": the chain of causes.
- After changing a setting, "what does it protect?": how things go wrong
  without it and what that costs, then what holds with it. Not only the
  mechanism, and not "before X, now Y".
- After anything else, "why is this needed?" or "why this way?": the one
  fact or constraint that answers it.

Leave out:

- What the diff already shows: file names, symbols, "add X to Y".
- The future: a later commit that builds on this one, what the change will
  enable, predictions. The body explains the change as it stands now.
- What prompted the change, as opposed to what makes it right: a ticket,
  the project's phase.
- Deployment or environment background.
- Defending the choice and absolute claims ("we never need …").
- Notes for whoever changes the code later: they go in a code comment, since
  nobody reads the commit then.

Plain words and concrete subjects: who did what, and when. Prefer the
general term over a roundabout one ("rolls back the payment", not "undoes
the payment it just made"). Keep one name per thing across the branch.

When the user doesn't understand a subject or body, first say in one
sentence, in their language, what you meant. Rewrite from that sentence, and
change only the words they pointed at.

## Revising

Fold changes into the commit they belong to with `--fixup` and autosquash.
What's easy to get wrong:

- `-m` can't be combined with `--fixup=amend:`. To reword, write the
  `amend!` commit directly:
  `git commit -m "amend! <target subject>" -m "<new subject>" -m "<new body>"`.
- When a conflict stops the rebase, finish the commit with
  `git commit --no-edit --cleanup=strip`. Without `--cleanup=strip` the
  `# Conflicts:` lines end up in the message.
- After rewriting a pushed branch, compare its messages with the remote:
  `diff <(git log --format=%B <base>..HEAD) <(git log --format=%B <base>..origin/<branch>)`.
- Run the checks on every rewritten commit, not only the tip, e.g.
  `git rebase --exec "<checks>" <base>`.
