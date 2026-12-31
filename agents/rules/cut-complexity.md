# Cut Complexity

Apply when you plan an addition, refactor, or rewrite, when you are tempted to add an abstraction, a layer, or a value threaded through several calls, or when you review code that is hard to trace. Remove before you build, make the smallest change that solves the problem, and leave the next reader less to hold.

Default to subtraction. Leave the design slightly simpler and more capable, behind the same or a smaller surface, than you found it.

Sequence:

- Remove dead code, redundant validators, and stub references first, then build on the simpler base.
- Cut before you polish: reach the minimum before investing in quality.

Scope:

- Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate. Measure the smallest change against the redesigned end state, not the current code. A bolt-on that is smaller today, but that you would not write if the requirement had been there from the start, is not the smallest change.
- Design for observed usage, not speculative edge cases. No speculative validators, parsers, or guards beyond what the spec demands.
- When a reference has no novel content, delete it rather than leave a stub.
- Simplify prompts: remove redundant instructions and excessive templates.

Reader load is the work a reader must do to understand code. It has two independent axes. Guard both.

- Layers between the question and the answer. Inline layers that only forward: wrappers with one caller, adapters with no second implementation, pass-through methods.
- Hidden or mutable state the reader must hold. Prefer returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync.
- Make each decision in one place, behind one source of truth, and pass consumers the result as a simple flag. Name each invariant once, at the boundary, not in every consumer.

The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or cut state.
