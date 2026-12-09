---
name: think
description: Delegate exploration of a search or planning question to a subagent and receive a compact synthesis, keeping the main conversation readable. Use only when explicitly invoked.
license: MIT
metadata:
  author: MjStryker
  category: discovery
  repository: "https://github.com/MjStryker/operator-agent-kit"
  status: experimental
  version: "0.3"
disable-model-invocation: true
---

# Think

For search and planning, not implementation. A subagent explores; you examine its synthesis and answer.

## Delegate

When you can create a subagent, you must create one before exploring; a wait or polling capability alone does not count. For a follow-up to an earlier `think`, continue that subagent when possible. Without subagents, explore here and say so.

Send two separate parts:

- **Request**: the operator's words, unchanged.
- **Context**: what the request refers to, the decision it serves, decisions and constraints from the conversation, target files, established findings with their source, leads already ruled out with their evidence, and when to stop exploring. Not unsupported hypotheses or a preferred answer.

The subagent explores read-only and returns only:

1. Its reading of the request, in one sentence.
2. Conclusions.
3. Evidence consulted for each, including evidence that limits or contradicts it, with a precise location (path and line, a short quote, or a URL with its access date).
4. Assumptions.
5. Open questions, each with the cheapest check that would settle it.

## Answer

Treat the synthesis as unverified claims. Reject or narrow conclusions whose evidence does not support them. Check the cited evidence for every conclusion that determines the answer or recommendation, most consequential first. Label other material claims as reported by the subagent and unverified. If decisive evidence is not checked, narrow or qualify the conclusion and carry the gap forward as an open question.

Answer concisely, in the operator's language, keeping checked findings distinct from relayed ones and carrying forward open questions that still matter with their checks.
