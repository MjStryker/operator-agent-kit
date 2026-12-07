---
name: fix-issue
description: Resolve a reported bug, review finding, CI failure, or other engineering issue with evidence. Use explicitly when the user wants the claim reproduced, its cause proven, and the smallest justified fix shown with the same reproduction before and after, without expanding scope.
license: MIT
metadata:
  author: MjStryker
  category: implementation
  repository: "https://github.com/MjStryker/operator-agent-kit"
  status: experimental
  version: "0.5"
disable-model-invocation: true
---

# Fix an issue

Treat the report as a claim. Resolve it with evidence, in this order: reproduce it, prove its cause, fix it as narrowly as possible, and show the same reproduction after the fix. A false alarm wastes as much time as a missed bug.

## Environment

Allowed without asking: anything the agent creates itself for the task, keeps isolated, and removes at the end; it stays allowed until removed. This includes a disposable working copy or worktree, a temporary directory, isolated test containers or services, a test database, and running the application, the tests, probes, or logging added inside that copy.

Ask the operator first before touching anything that existed before the task or does not belong to the agent (uncommitted work, other people's environments, services that were already running), shared or external systems (shared databases, remote services, tickets, chat, remote repositories), or real devices.

When work is delegated, give each subagent this rule unchanged; a brief must not narrow it. A subagent that needs something on the ask-first list reports the need to the agent that delegated, which asks the operator. When a useful test was not run, say so at the top of the report with the reason.

## 1. Reproduce: the before

1. Locate the implicated behavior and cite the code, configuration, logs, test output, or diff involved. Do not classify from a matching name alone.
2. Attempt to reproduce the reported problem from a clean state, in an isolated environment allowed by *Environment*. Record the result as the before: the exact command and its raw output with the exit code, a failing test, or a screenshot for a user interface. This step is required. Neither the agent nor a brief given to a subagent may remove, shorten, or replace it with reasoning about the code. It counts as a reproduction only if the problem appears when you follow the report (its command, steps, or inputs) with the project's code as it is. Recreating conditions you suspect (a stub, a delay, an ordering, jobs run together) shows a possible mechanism, not the reported problem. If it is not reproduced, go to *Decide*: proving a cause applies only to a reproduced failure.
3. When an MR or branch is relevant, compare the exact change with its known target branch and inspect recent commits when they clarify intent. Determine whether the behavior was introduced by the change, is pre-existing, is already fixed, or lies outside the diff. Do not guess the target branch.
4. When the report says it worked before, replay the reproduction on the last version without the problem and inspect what changed since (tags, log) before forming a hypothesis; say when that version is unknown.

If reproduction is truly impossible because a device, account, real data, or external system is out of reach, say so at the top of the report with the reason and what would be needed to reproduce. Do not fix blind on a cause that is not established.

## 2. Prove the cause

1. Read raw outputs (exit codes, statuses, logs) rather than the displayed message, which can hide the real failure.
2. Prove the cause both ways: with the cause present, the problem appears; with it removed or bypassed, the problem disappears.
3. Trace affected callers, consumers, contracts, tests, persistence, and runtime paths far enough to establish impact and avoid breaking another use.

Until the both-way proof holds on the reproduction, the cause is not established. Rank the hypotheses by evidence for and against, with what would settle each: instrumentation, a condition to recreate, a record to obtain.

## 3. Decide

Record the truth of the claim separately from what should happen next.

Claim status:

- `false positive`: the reported behavior is absent, already fixed, or based on a mistaken reading;
- `confirmed`: the problem is reproduced and its cause proven both ways on that reproduction;
- `not established`: anything else, including a credible report that was not reproduced or a cause that is not proven.

For a confirmed issue, choose one disposition:

- `fix now`: the issue is in scope and the correct behavior is sufficiently clear;
- `defer`: the issue is real but belongs to a separate change or named owner;
- `accept`: changing it would be disproportionate or the behavior is an accepted limitation.

Do not treat “edge case,” “legacy,” or “outside this MR” as proof that an issue is unimportant. Explain impact and the concrete reason for the disposition.

## 4. Fix

- For `false positive`, `not established`, `defer`, or `accept`, do not edit or propose a fix, even when the request asks for one. Report the evidence and the next resolving action, if any.
- For `fix now`, first show in your reply the before from step 1 and the both-way proof from step 2. If you cannot show both, the status is `not established`: do not edit. Then implement the smallest complete fix. Inspect affected call sites and contracts. Add or update a regression test when it provides meaningful protection, and show that it fails without the fix. Run the relevant checks.
- Ask the user only when a missing decision changes observable behavior, scope, risk, ownership, or another material tradeoff. Otherwise make and state the narrowest supported assumption.
- Do not perform adjacent cleanup.

## 5. Show the after

After a `fix now` change, rerun the same reproduction as the before, with the same command, test, or screen, and record each result in the report table. In every case, remove what you created for the investigation.

## Report

Include:

- at the top, a reproduction that was impossible or a useful test that was not run, with the reason and what would be needed;
- claim status and, when confirmed, disposition; otherwise the next resolving action;
- a table with one case per row: the exact command or steps, the result without the fix (the base), and, for `fix now`, the result with the fix; a cell not run says so, and is also listed at the top;
- after the table, a short section telling the user how to replay these cases themselves: the commands to run, and from which directory or version;
- the cause with its both-way proof, or the ranked hypotheses;
- evidence and impact;
- changes made, affected surfaces checked, and verification results for `fix now`;
- unresolved information or `none`.
