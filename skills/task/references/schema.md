# Schema

One Markdown file per task: `{id}.md` in its personal or project store. Required headings are always present; use `_None._` when empty.

## Naming

- `id` = kebab-case slug, `[a-z0-9-]+`, max 64 characters, unique across the active and archived directories of its store, **equals the filename stem**
- On `define`, slugify the title (lowercase, hyphens, strip other characters, trim hyphens, truncate to 64). If the operator supplies a name, slugify that instead.
- On collision: ask for a distinct id. Do not silently suffix.

## Header

```yaml
id: shared-session-state
title: Session state remains consistent across clients
scope: project
status: open
createdAt: 2026-09-10T14:58:00Z
updatedAt: 2026-09-10T16:20:00Z
```

| Field | Required | Values / notes |
|---|---|---|
| `id` | yes | Filename stem |
| `title` | yes | Human title; body H1 matches |
| `scope` | yes for new files | `personal` \| `project`. A pre-0.4 file without it is a legacy personal task. |
| `status` | yes | `open` \| `paused` \| `done` \| `abandoned` |
| `createdAt` | yes | ISO-8601 UTC, set on `define`, never rewritten |
| `updatedAt` | yes | ISO-8601 UTC, set on every successful write. Last write, **not** claim validity. |

No other header fields. Optional project/repo context belongs under **Constraints and non-goals** if it constrains the objective.

## Body

```markdown
# {title}

## Objective
The main goal. What done looks like. Not a solution, not a plan. Stable after define; rewrite only as a rare refinement (conflict in sync).

## Sub-steps
Optional decomposition of the objective. Still the goal (parts of “what done means”), not implementation tasks. Add or modify freely via sync when they do not contradict the main objective. A child task created by `decompose` is referenced here by id; its own file defines its contract.

## Success
Observable signs the objective is met. Operator-owned.

## Failure
Observable signs this is the wrong outcome, or that work should stop.

## Constraints and non-goals
Hard constraints, then non-goals. Do not silently add scope. A constraint that rests on an external fact needs a **Premise**; the constraint itself is authority, not a scored claim.

## Premises
Durable factual claims on which the objective, constraints, or decisions depend. Labeled `P1.`, `P2.`, … in order of addition; never deleted or renumbered, only superseded. Record basis, authority, evidence, assessment time, and any known revalidation condition. Support and validity are **derived when the task is read** (`premises.md`); never store labels such as `current` or `corroborated`. `_None._` when empty.

## Key decisions
Labeled `D1.`, `D2.`, … in order of addition; never renumbered. Each: the decision, and why if known. Authority is the operator or a policy; justification may rest on Premises. Not a changelog of the chat, not a list of commits.

## Open questions
Unresolved material questions about the objective, bars, or trade-offs. Remove when answered (answer goes to Key decisions, Constraints, Premises, or a sub-step). Not “what should we code next.” Already unresolved: do not apply the four axes here.

```

Task contracts do not store harness discussion ids. Pre-0.4 files may contain a legacy `## Sessions` section: frozen metadata, still valid for lookup. Preserve it; never add, migrate, or remove entries implicitly. New files omit it, and new bindings go only to the local `BINDINGS_FILE` (`core.md`).

### Optional relationships

Add `## Relationships` only when the task consumes context or a verified result owned by another task. Do not duplicate the referenced task's objective, status, decisions, premises, or criteria.

```markdown
## Relationships
- Charter: `docs/charters/durable-workflow.md`
- Parent: `parent-task-id`
- DependsOn: `other-task-id` — result this task builds on
- Uses: `parent-task-id#P2`, `parent-task-id#D1`
```

- `Charter` identifies the project capability this task contributes to. It is valid only on a project task and uses a project-relative charter path.
- `Parent` identifies the objective this child contributes to.
- `DependsOn` identifies another task whose result this task builds on. The consumer owns this dependency declaration. The dependency is satisfied once that result is available to build on, for example on a branch the consumer can stack on; it does not require the dependency's merge request to be merged or its status to be `done`. When a merge or a `done` status really is required, say so in the line's description.
- Tasks are objective boundaries, not delivery units. How many branches or merge requests carry the work is a plan decision: several tasks may ship in one merge request, and one task may span several.
- `Uses` references premises or decisions at their owning task. Do not copy them into the consumer.
- Bare task ids resolve within the current task's store, checking the active directory first and then its `archived/` directory. Cross-store references use `personal:{id}` or `project:{id}` and follow the same order. Signal duplicate active/archive ids, missing or invalid references; do not silently discard them.
- Parent and dependency relations must not form cycles.

In a parent's `## Sub-steps`, reference a materialized child without repeating its contract:

```markdown
- `child-task-id` — contribution to the parent objective
```
