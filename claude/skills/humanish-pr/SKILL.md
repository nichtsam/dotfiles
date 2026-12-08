---
name: humanish-pr
description: Write pull request titles and bodies a reviewer can take in at a glance. Use when drafting, opening or updating a PR title or description, and after a branch with an open PR was rewritten or gained commits, to check whether its title and body still match.
---

# Humanish PRs

The body is for a reviewer who hasn't followed the work. In a few seconds
they should see what changed and what they have to do. Reasons live in the
commit bodies, so the PR body lists changes.

## Flow

- Above the draft, in the same message, say in one or two sentences in the
  user's language what the PR does.
- Show the full title and body every round, and change only what was named.
- Run `gh pr create` or `gh pr edit` only when asked, with `--body-file`.
- When a branch with an open PR is rewritten or gains commits, say whether
  the title and body still match.

## Title

Follow the title format of the repo's recent PRs, e.g. `type(scope): …`.
Cover the whole PR rather than one commit's purpose. Changes, not benefits:
`build: update the bundler configuration`, not `build: make builds faster`.

## Body

Pick the shape by what the PR is:

- **One commit whose message says it all, with nothing to do by hand**:
  leave the body empty, or use the commit body.
- **A fix**: one line on what changes, then the chain of why it was wrong,
  even when it's a single commit.
- **Several commits in one area**: one plain line per commit, with at most
  half a sentence of reason: "Remove the export step. Nothing reads its
  output."
- **A feature across modules**: the template below. One `###` per module or
  area, not commit order, which scatters one feature across many lines. Name
  the core pieces and skip small refactors.

When the PR adds or removes a capability of a module, put a `diff` block of
the module's core capabilities before its details, so the reader sees the
change against what was already there: the three or four that define the
module as context lines, `+` for added, `-` for removed. Name each by what
the module does for its callers, not by function or file.

In a stack, describe only this PR's layer.

Anything someone has to do by hand before or after merging gets its own
section. When it covers several topics, give each topic a `###` and one fact
per line.

Lines:

- Drop mechanism the reader can't act on.
- When a change could touch existing behavior, one line on what stays
  untouched.
- Anything deliberately kept from users or the public docs gets one line
  saying so.
- Plain words and concrete subjects, the general term over a roundabout one
  ("rolls back the payment", not "undoes the payment it just made"), and one
  name per thing. No predictions, defenses or absolute claims.

Leave out:

- "Stacked on #N", commit hashes, file names.
- Reasons the base PR or a code comment already gives.
- "Not tested yet" or "Out of scope" sections, and dependencies the PR
  doesn't touch. They read as if the PR were unfinished. If a reviewer
  would wonder why something can't be exercised yet, write one factual line
  on what's missing and how it was verified instead.
- Links to the ticket or PR that surfaced a standalone fix. The fix stands
  on its own.

## Template

````
## Changes

### <Module>
```diff
  <Core capability that stays>
+ <Added capability>
- <Removed capability>
```
- Add `<Interface>` and its `<Implementation>` implementation. <What it does.>
- Add the endpoints:
  - `<METHOD> <path>` <what it does>.

### <Module>
- <One line per change.>

## After the merge

<What to do by hand, where, and why it isn't automatic.>
````
