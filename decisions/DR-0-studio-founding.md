# Decision Record DR-0: Studio founding

- **Date:** 2026-12-23
- **Status:** Accepted
- **Decider:** founder
- **Consulted:** @director (proposed)

## Context
A software engineer new to game development wants a persistent AI studio:
one orchestrator contact, specialist agents for sound, world, game theory,
combat, animation, and tech, growing over time.

## Decision
Unity (LTS) + Aseprite pipeline on the founder's Windows 11 machine;
seven-agent base roster (@director orchestrating @designer, @worldbuilder,
@combat, @sound, @animator, @techdir); founder talks only to @director;
specialists are hired only with founder approval. First project scoped to
be completable in weeks.

## Alternatives considered
| Option | Why not |
|---|---|
| Godot / custom engine | Founder already has Unity; LTS stability and C# fit their background |
| Flat roster without orchestrator | Multiple concurrent specialist chats create context fragmentation for the founder |

## Consequences
- **Positive:** clear single point of contact; specialists share tooling.
- **Negative / accepted costs:** @director is a bottleneck and its context
  is the most loaded — mitigated by the DR-1 documentation protocol.
- **Revisit if:** the founder changes engine/platform or roster shape.
