# Fix Root Causes

Apply when debugging, or when a fix has failed a test, check, or other gate. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate. After two failed fixes that share a premise, test the premise before you write a third.

Fix the fault, not the place where it surfaced. The root cause is the first place the system did something it should not do, or failed to handle a state it should handle.

- Reproduce first. Ask "why" until the answer is a wrong decision in the code. When stuck, instrument and read the actual state.
- Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check there hides the bug, so find what produced it. Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug.
- Fix the pattern, not the instance. Find every place with the same fault.
- If the deciding fact took a deep dig, propose the cheap, always-on signal that would have shown it at first look.

## When fixes keep failing

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes. Do not start the next fix until you have:

- Written the premise down: the one sentence every failed fix assumed.
- Tested it. Find an observation that would come out differently if the premise were false, and make it. Look at how the failures are distributed, not only at how large they are.

If the evidence contradicts the premise, look for what the failures share that it did not predict. If one part always lands on the losing side, change what puts it there instead of adding a mechanism that cleans up after it.
