---
name: explain
description: Explain a problem and its solution(s), or a complex concept, in a short visual page. A subagent writes the page; the main agent checks it before showing it. Use only when explicitly invoked.
license: MIT
metadata:
  author: MjStryker
  category: explanation
  repository: "https://github.com/MjStryker/operator-agent-kit"
  status: experimental
  version: "0.1"
disable-model-invocation: true
---

# Explain

Explains either a problem and its solution(s), or a complex concept (a mechanism, an architecture, an algorithm, a protocol).

Written in one pass, an explanation can ship wrong: a missing key step, a mechanism described as the code does not run it, a result shown on one side only of a before/after, a misnamed version, a miscounted test total. Hence two roles.

## Roles

- **The subagent writes.** Self-contained brief: the operator's request as is, the repository, the branch or merge request, the files, the tests, what was observed (and how); for a concept, what the operator already knows and what they need it for.
- **The main agent checks** with the checklist below and never shows an unchecked page.
- Delegate even for a small change, whenever the harness offers subagents.
- Subagent not possible: the main agent writes the page, applies the same checklist, and says so.

## The page

HTML in the operator's language, plain words, readable in light and dark themes. Show it in the conversation if the harness can; otherwise write an HTML file and give its path. Load a diagram or chart skill when the harness offers one.

**Short first.** The top of the page answers in 3 to 5 sentences, read in under 2 minutes:

- a problem: its concrete effect, then its cause, then the fix;
- a concept: what it is, what it is for, and how it works in one idea, starting from what the operator already knows.

Everything below is optional and present only if the question calls for it: mechanism, a concrete example followed step by step, options compared, limits. When a change is explained, the before/after below is required.

**One visual per idea that text cannot carry; its form follows what it explains:**

| What is explained | Form |
|---|---|
| Options compared (principle, cost, limits, choice) | table |
| Who calls whom, in what order | sequence diagram |
| States of an object and what moves it | state diagram |
| Path of data between components | flow diagram with arrows |
| Numbers (time, size, frame rate) | chart |
| A code change | short code excerpt, before/after |
| A visible change | screenshots, before/after |

Not allowed: a box that only holds text (write the text), a diagram that repeats the paragraph next to it, a vertical stack of boxes standing for a list of steps (use a numbered list or a sequence diagram). Real file and function names in every visual, where the topic has them.

**One before/after**, when a change is explained, for the main case only: a single starting situation, identical on both sides; two columns named after the real version (main branch, first version of the change, final version…); numbered steps with the state of the data; final result ✗ or ✓ on both sides; source of the proof (observed on a running system, unit tests only, deduced from the code). Other cases are rows of a table: case, before ✗/✓, after ✗/✓, proof (one per side when their sources differ).

## Checklist (before showing)

- Each scenario and each described mechanism re-read in the code or the cited source.
- No missing step.
- Each element of the example followed to its final state (on both sides when versions are compared).
- One line = one step, without mixing step and mechanism.
- Each "before" has its "after", crash included (when a change is explained).
- Version and component names = real commits, branches, files or functions, where they exist.
- Each number recounted at the source: test output rerun or re-read.
- Each proof names its real source, separately for before and after.
- The top summary covers its three points (effect, cause, fix; or what it is, what it is for, how it works), is read in under 2 minutes, and nothing below repeats it.
- Each visual teaches something the text alone does not; no box holding only text; the visuals are not all the same form unless the topic requires it.

A defect found: fix it (or have it fixed), check again, and tell the operator what was fixed.

## For the operator

The page, plus 3 lines in the conversation, in the operator's language and plain words: what it explains, what is checked, what is not.
