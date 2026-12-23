# Decision Record DR-2: Layered roster with isolated research lane

- **Date:** 2026-12-23
- **Status:** Accepted
- **Decider:** founder
- **Consulted:** @studio-director

## Context
The initial 7-agent roster mixed decision-makers and hands: the Technical
Director was sole author of all code, and every specialist would have
burned context on web searches. The founder wanted specialist context
protected and low-level agent context kept cheap and resettable.

## Decision
Ten-agent roster in three layers:
- **Decide/spec:** @studio-director, @game-designer, @world-builder,
  @combat-designer, @sound-designer, @animator-artist, @tech-director
- **Execute:** @gameplay-coder (C#/Unity from @tech-director's specs),
  @asset-operator (Blender/Aseprite/Unity editor from specs)
- **Isolated lane:** @research-analyst — the only agent that browses;
  returns distilled, cited answers so specialists never search

Implementers work from spec files, write results back to files, and are
context-disposable by design.

## Alternatives considered
| Option | Why not |
|---|---|
| Keep 7 agents, @tech-director writes all code | Fills an architect's context with implementation churn; harder to reset safely |
| Let specialists search the web themselves | Duplicates research effort and bloats every specialist's context |

## Consequences
- **Positive:** specialist context stays curated; implementation sessions
  can be discarded freely; research is deduplicated and cited.
- **Negative / accepted costs:** 10 profiles to keep coherent; @studio-
  director becomes the routing bottleneck — mitigated by the file protocol
  (DR-1) and by allowing direct deep-work chats with a specialist when
  coordination isn't needed.
- **Revisit if:** routing overhead visibly slows small tasks, or a role
  proves redundant on the first project.
