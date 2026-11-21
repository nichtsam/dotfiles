---
name: guards-worth-having
description: Guards worth having — which ways an intent can break deserve a test or a stronger guard, and why. Use when implementing a change, or writing, reviewing or deleting tests.
---

# Guards worth having

## 1. Decompose the intent

If `docs/intent-tree.md` exists, start from it (see below).

Split the purpose of the change, or of the code under review, into the **intent
tree**: big intents named by what a user or the operator gets, each spanning
every layer it runs through, then split into the smallest intents. A means
(logging in, refilling stock) is not an intent; it goes under the intent it
serves. Write the tree before reading the internals, then check that every entry
point (routes, pages, scheduled jobs, emails sent) lands under an intent. An
intent the code never expresses still gets its place.

For each small intent and each composition, write what should happen, what must
not (another user's data touched, a send repeated, a role gained), and how it can
break.

Compositions break in ways their parts don't: two features meeting (an item swap
against a daily cap), two drawing on one budget (login codes and daily sends from
one email quota), two runs racing for one row, a crash between two steps. Look
across big intents, not only within one.

Done when every intent and composition has its must-not written, even if empty.

### Starting from the file

- Match every entry point to an intent; add or remove intents to fit.
- Decompose again the intents the change touches.
- Check new and changed intents for compositions against every big intent.

## 2. Weigh each break

A break counts when today's code has it or a future edit can cause it; one the
type system or the platform rules out is guarded. Judge the harm where it lands,
usually the composed, user-facing outcome.

Leave a break unguarded when it can be fixed at any time and its **residue**
(what it leaves behind, including what was lost while broken) is resolved at
negligible cost, by us fixing it or by users correcting or adapting to it, summed
over everyone affected: layout, copy, a cache a day stale, one user's setting
wrong.

Everything else is worth guarding. Residue is large when a break reaches many
people or is hard to undo: data deleted, a role gained, data leaked, an email
sent, money spent. Weigh the amount: every user's setting overwritten is worth
guarding, since each fix is cheap but the sum is not, and some users never
notice.

Detection speed earns no discount: a deletion or a send leaves its residue the
moment it runs.

## 3. Pick the guard

Prefer a guard that makes the break impossible: a type, schema parsing at the
boundary, a database constraint, an operation safe to repeat (idempotency key,
conditional update). A test catches only the paths it runs. When the strongest
guard needs a design change, propose it and let the user decide.

- A guard kept apart from the code it protects (a database constraint, a check
  in shared middleware) can vanish in an edit elsewhere; when its break is worth
  guarding, a test exercises it.
- Every other break worth guarding gets a test. A costly test (real time, a real
  external service, flaky) is worth it when the harm outweighs the cost, judged
  over future edits; for large, irreversible harm it always is.

## 4. Place each test

- Test each break at the layer that enforces the rule; one test may catch
  several. Intricate logic in a small intent gets its own cheap, precise test.
  One test per intent is no goal.
- A must-not break becomes a **bystander** test: seed someone else's data and
  check after every test that it is untouched.

## Existing tests

Keep a test while its break is worth guarding and no other test catches it.

## Report

Lead with **To act on**, one line each: breaks worth guarding with their guards,
existing tests to fix, merge or delete, and choices for the user (design changes
that would rule a break out, open choices in the intent with defaults picked for
minor ones).

Then one section per big intent, each composition under the intent where its
harm lands, every break with one verdict:

- **Worth guarding**: its guard, and why.
- **Already guarded**: what catches it, and the premise that holds.
- **Left unguarded**: why its residue is negligible.

Close each section with its existing tests to fix, merge or delete, and why.

## Write the file

Write the tree back to `docs/intent-tree.md`, in the change's commit when there
is one: the purpose, each intent with a backtick id (`daily`, `daily.one`) and
what should and must not happen, then the compositions with the ids they join.
Breaks and verdicts stay in the report.
