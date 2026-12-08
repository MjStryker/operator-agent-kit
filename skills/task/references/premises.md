# Premises

Read in `define`, `decompose`, `sync`, and `resume`. The `## Premises` section itself is described in `schema.md`.

Apply the four axes only to **factual premises**. Do not mark the rest of the file.

| Content | Treatment |
|---|---|
| Objective, success, failure | Operator contract. Not a claim to score. |
| Decision | Operator or policy authority. Justification may rest on premises. |
| Constraint | Explicit authority. If it rests on an external fact, that fact is a Premise. |
| Factual premise | All four axes. |
| Open question | Already unresolved. |
| Status, scope, `createdAt` / `updatedAt` | Management metadata, not epistemic. |

```markdown
P1. **Claim:** The session state is shared between all clients.
   - Basis: observed
   - Authority: import
   - Evidence:
     - supports (independent): `https://example.invalid/example/example-app.git` `src/session/state.ts` @ `a1b2c3d`
   - AssessedAt: 2026-09-11T08:00:00Z
   - RevalidateWhen: `src/session/` changes (same repo)
```

Labels `P1`, `P2`, … and `D1`, `D2`, … are written literally. Premises are never deleted or renumbered; retire one by setting `SupersededBy`.

### Stored (producer writes)

| Field | Required | Role |
|---|---|---|
| Claim | yes | The factual statement |
| Basis | yes | Declared by whoever produces the claim (`observed`, or another short declared token) |
| Authority | yes | Who may establish or promote it: `operator` \| `policy` \| `import` \| `agent` |
| Evidence | no | List of pointers, each marked `supports:`, `supports (independent):`, or `contradicts:`. Needed for corroboration and contestation. |
| AssessedAt | yes | ISO-8601 UTC when this record was last assessed |
| EffectiveFrom | no | Applies only after this instant |
| RevalidateAfter | no | After this instant → `stale` |
| ExpiresAt | no | After this instant → `expired` |
| RevalidateWhen | no | File, schema, dependency, or event whose change invalidates the observation |
| SupersededBy | no | `P{n}` or `D{n}` that replaces this one |

`Authority` values: `operator` — the operator stated it; `policy` — a written rule the operator has adopted; `import` — taken from an external authoritative source (spec, vendor doc, upstream repo) named in Evidence; `agent` — asserted by an agent from its own inspection. An agent-produced claim stays `Authority: agent` until the operator or a policy promotes it.

### Evidence pointers

Mark a supporting pointer `supports (independent):` only when the referenced artifact was produced independently of the claim's producer: by the operator, by an external source, or by a different model in a separate context. Evidence the producer created or wrote down itself, including a record of another model's output written by the producing session, stays a plain `supports:`. When independence is unknown, use plain `supports:`. An agent never upgrades its own pointer to independent; the operator may.

Evidence in a personal task must be resolvable from any workspace: name the repository remote URL, or an absolute path when no remote exists, plus path and revision. Evidence in a project task may use a project-relative path plus revision. A citation names the document and locator.

### Derived at read time (never written)

Support — from the stored Evidence list only (the skill does not go looking for new evidence; that is `sync`'s job):

- `uncorroborated` — no supporting pointer is marked `supports (independent):`
- `corroborated` — at least one `supports (independent):` pointer
- `contested` — both supporting and `contradicts:` pointers present
- `refuted` — `contradicts:` pointers present and no supporting pointer

A supporting pointer is either form of `supports`. Pointers written before the independence marker existed are plain `supports:`, so their premises read as `uncorroborated` until the operator marks an independent pointer.

Validity — from dates, revisions, and invalidation events, **not from elapsed time alone**. Check in this order; first match wins:

- `not_yet_valid` — `EffectiveFrom` is in the future
- `superseded` — `SupersededBy` is set
- `expired` — `ExpiresAt` has passed
- `stale` — `RevalidateAfter` has passed, or a `RevalidateWhen` event has occurred, or a supporting evidence pointer's referenced path differs between its recorded revision and the current checkout of that repo (`git diff --quiet {revision} -- {path}` is non-zero). **HEAD having moved past the revision is not by itself stale.**
- `current` — recorded validity conditions still hold
- `unbounded` — no validity condition was defined

`unbounded` means “cannot be aged automatically,” not “true forever.”

If `RevalidateWhen` or an evidence revision cannot be inspected (repository not present, path or revision not resolvable), do not call the premise `current`. Say validity is **unchecked** (resume signal only, not a stored field).

Display tuple when a premise must be shown:

```text
[observed · uncorroborated · current · import]
```

Order: basis · support · validity · authority.
