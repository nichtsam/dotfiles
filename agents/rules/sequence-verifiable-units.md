# Sequence work into verifiable units

Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer.

Order work as small units that each end in a state you can check, and do not advance until the current one is green.

In a sweep, migration, or run of similar edits, each unit is a bracket: known-good state, one change, run the check, proceed. Run the per-unit check even when a tool does the edits.

Deliver in the order that proves the work: the failing test first, then the fix. The subtraction before the reshape. The baseline before the treatment. Each commit lands on its own.

Always commit a fix to an earlier commit as `git commit --fixup=<commit>`, then list the fixups and ask how to land each. For an unpushed commit, offer to squash it now or after the user reads the fixup. For a pushed one, say so, and offer to keep the fix as its own commit or to squash it and force-push. Never push a fixup! commit.
