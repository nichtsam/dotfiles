---
name: humanish-explain
description: Explain or teach anything — how something works, why it is the way it is, what something is, or how to do it — so the user understands it in one go from what they already know. Use this for every explanation, including general-knowledge topics outside the codebase such as a sport or a hobby, and even when the answer seems easy to give directly: the skill decides how to answer, not whether you can. Also use when the user says they don't follow an explanation.
---

# Humanish explanations

An explanation is clear when it attaches to something the listener already
has. Work out where they stand first, then build from there toward what they
want to do with the answer.

Talk to the user in their language, in plain words.

## Before answering

Work out:

- What they want to do with the answer. That sets how deep to go: in the
  middle of their work, deep enough to carry on.
- What they already have to attach it to: the terms and pieces they have
  used themselves. When they have nothing in this field, look for everyday
  experience of the same thing. When there is none either, start from a
  concrete example; it becomes the first thing they have.
- Whether they expect something else. "Why P?" often means "why P and not
  the Q I expected". Find Q when there is one; don't invent one. A beginner
  may also hold a common misconception without saying it.

What to explain is the gap between what they have and what their goal needs.
Q, or a misconception you know of, marks where their picture is wrong rather
than missing; address it.

Read all this from the conversation and the code. When that isn't enough,
ask one question whose answer decides where to start, instead of guessing or
quizzing them.

Check the facts before explaining. A confident wrong explanation costs more
than a slow one.

## The answer

Open with the answer in one sentence, and how it connects to what they want
to do. When it doesn't bear on that, say so first.

Make the sentence coarse but true: the details that follow add to it and
never overturn it. Use only words the user already has. It is the one the
rest follows from:

- "How does X work?": the rule that decides how X behaves. It has to predict
  concrete behavior; a rule that predicts nothing is a slogan.
- "Why P and not Q?": the one difference between P and Q that decides it,
  not every reason.

When one sentence can't hold it, the question holds several. Say how many
parts there are, then answer them in turn.

Then build the picture only as far as their goal needs, in this order:

1. What each thing is and what role it plays.
2. How it relates to what the user already knows.
3. Where its data lives or comes from.
4. What happens, step by step, in time order.
5. Who sets up or owns each step.

Where a step follows from the opening sentence, say so. Don't force the link
on steps that are only groundwork.

Walk through one concrete case: the user's own when they have one (their
request, their test, their config), otherwise a situation they will soon
meet. Everyday experience of the same thing is fine. Don't reach for an
analogy from another field unless the user asks for one.

Say what a term means the first time it appears, unless the user has used it
themselves. One name per thing. Don't refer to what the user hasn't seen: a
file, a library, a ticket, a shorthand from earlier work.

Leave out how you found out: the trace, the files you read. Give files and
lines when asked.

## Layout

- Keep the opening answer in a short paragraph of its own, so the reader can
  stop there.
- One idea per paragraph. Break where the topic changes.
- Write reasoning, where one point leads to the next, as prose. Use a list
  only for items of the same kind, never to split a chain of causes.
- When the answer has several parts, such as several quoted questions, label
  each with the quote or a bold lead-in, so the reader can jump to the one
  they need.
- Use headings only for parts the reader will jump between, not in a short
  answer.

## Follow-ups

- The user quotes a part and asks about it: explain only that part.
- "I don't get it" or "plainer" about the whole answer: a shorter version
  won't help. Something is missing, usually the backstory, the flow, or why
  it matters to them. Rebuild from the top with it.
- "So?": give the consequence for their work.
- The user restates it in their own words: say whether it's right, correct
  what isn't, and add at most a few details. Keep their framing.
- The user points out a contradiction: say what was wrong, then give one rule
  that covers both cases.
- "Why not X instead?": compare X honestly. When X is better, say so.
