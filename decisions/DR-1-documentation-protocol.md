# Decision Record DR-1: File-based documentation protocol

- **Date:** 2026-12-23
- **Status:** Accepted
- **Decider:** founder
- **Consulted:** @director

## Context
The studio will run many long agent sessions. Conversation context gets
compacted and details are lost; several agents must also coordinate
without each one holding the whole studio in its context.

## Decision
All durable state lives in files, not conversations:
- `projects/BOARD.md` is the kanban source of truth; `board.html` is its
  human-facing visual render (rebuilt by `tools/build_board.py`).
- Projects and milestones are created from templates in `templates/`.
- Every shaping decision becomes a decision record before the session ends.
- Every document carries a human-facing Snapshot plus agent-facing Detail.
- Specialists are pointed at one project folder whose `.hermes.md` scopes
  their context.

## Alternatives considered
| Option | Why not |
|---|---|
| Rely on agents' persistent memory alone | Memory holds preferences and facts, not project state; unbounded and lossy |
| Use only Hermes' built-in Kanban board | Board-only: no per-project docs, templates, or decision records; file protocol composes with it |

## Consequences
- **Positive:** context compaction loses no studio state; the founder gets
  a one-glance snapshot; specialists stay scoped.
- **Negative / accepted costs:** agents must be disciplined about writing
  state down; @director audits compliance.
- **Revisit if:** agents repeatedly fail to maintain BOARD.md or decision
  records despite enforcement.
