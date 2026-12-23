# Decision Record DR-3: Linear replaces the local board as system of record

- **Date:** 2026-12-23
- **Status:** Accepted
- **Decider:** founder
- **Consulted:** @studio-director

## Context
The studio ran a local kanban board (projects/BOARD.md + generated
board.html + a cron rebuild) plus file templates for projects and
milestones. The founder connected Linear and wants one place for
documenting, planning, brainstorming, work breakdown, milestones, and
projects.

## Decision
Linear (team MOI — Moist Studios) is the system of record for projects,
milestones, issues, statuses, documents, and decision records. The local
board (BOARD.md, board.html, build_board.py, the refresh cron job) and
the project/milestone file templates are removed. Local files remain
only for shared agent context (STUDIO.md, docs/protocol.md, souls/) and
the pre-Linear decision archive. Every agent's SOUL.md references Linear.

## Alternatives considered
| Option | Why not |
|---|---|
| Keep the local board alongside Linear | Two trackers drift; agents and founder would disagree about status |
| Mirror Linear into local files | Duplicate state to maintain for no gain |

## Consequences
- **Positive:** one shared truth the founder already uses; issue states
  ARE the status; docs and brainstorming live where the founder reads.
- **Negative / accepted costs:** depends on the Linear connector being
  available to every agent session; agents must use Linear tools.
- **Revisit if:** Linear access is missing in agent sessions.
