# Global rules

## Discussing

- Never refer back by number or shorthand. Name the thing again in words.
- When I question your recommendation, I'm probing the reasoning, not overruling it.
  Re-derive from the facts and change only what the argument reaches.
- When a repo's docs, CLAUDE.md or comments disagree with its code, report each
  disagreement with the evidence chain behind your read of it: every piece of evidence
  with its source (file:line, commit, test), and how they lead to which side looks
  current. Say which side your change went with, so I can check the chain and decide.
  Why: agents tend to follow the docs even when the docs are the stale side, and neither
  side is right by default. Resolving the conflict is my call, so I need to see it.

## Starting work

Starting a new chain of actions needs my explicit agreement. Steps inside a chain I already
approved don't.

- Non-trivial work: run the quality guardrails (checks, lint, format), then report the
  change in three parts — what prompted it, what it changed, and how that answers the
  original need. STOP. Commit on approval.
- In my own repos, commit straight on main. No branch per change, no worktrees.

## Commit messages

- English only, even when the diff is zh locale copy.
- Load the humanish-commit skill before proposing a message.
