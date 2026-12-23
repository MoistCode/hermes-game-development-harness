# Hermes Game Development Harness

A ready-made AI game studio for [Hermes Agent](https://hermesagent.com/docs):
one **Studio Director** you talk to, nine specialist agents behind it, and a
written protocol that keeps context lean and decisions durable.

Built for a solo developer new to game dev. The Director translates your
intent into game-development language, asks clarifying questions when your
intent is unclear, routes work to the right specialist, and only adds new
specialists ("hires") with your approval. **Linear** is the studio's system
of record — projects, milestones, issues, documents, decision records.

## What you get

- **10 agents** provisioned as Hermes profiles: `@studio-director`,
  `@game-designer`, `@world-builder`, `@combat-designer`, `@sound-designer`,
  `@animator-artist`, `@tech-director`, `@research-analyst`,
  `@gameplay-coder`, `@asset-operator`
- **Layered roster** — decide/spec at the top, execute at the bottom, an
  isolated research lane so specialists never search the web themselves
- **Documentation protocol** (`docs/protocol.md`) — Snapshot + Detail
  documents, decision records, issue-driven work, compaction recovery
- **Decision records** (`decisions/DR-0…DR-3`) — the founding decisions
  (why profiles, why the layers, why Linear)
- **Shared studio context** (`STUDIO.md`) — auto-loaded for every agent
  working in the folder: roster, Linear conventions, working agreements
- **Reproducible setup** — `config/roster.json` + `scripts/setup_roster.py`

## Quick start

Prerequisites: Hermes Agent installed and authenticated on your machine,
the Linear connector connected with team **MOI — Moist Studios** (or edit
`STUDIO.md` for your own team), and the Unity / Blender / Aseprite apps
you plan to use.

```bash
git clone https://github.com/MoistCode/hermes-game-development-harness
cd hermes-game-development-harness
python scripts/setup_roster.py
```

Then add your provider keys (OpenCode Go primary, CommandCode second,
OpenRouter third) — double-click `add-opencode-key.cmd` and paste each key
when prompted, Enter to skip one you don't use.

The script is idempotent: it creates missing profiles, copies each persona
into its profile's `SOUL.md`, sets display names, and applies the model
settings from `config/roster.json` (deepseek/deepseek-v4.1-flash-1214 via
OpenRouter, reasoning effort high). Re-run it after editing any soul file.

Then open Hermes Desktop, pick **Studio Director** from the Agents rail,
and describe your game idea.

## Repo layout

| Path | What it is |
|---|---|
| `STUDIO.md` | Shared context auto-loaded for agents working here |
| `docs/protocol.md` | The documentation protocol every agent follows |
| `config/roster.json` | The roster manifest: profiles, descriptions, persona paths, model settings |
| `scripts/setup_roster.py` | Provisions / re-syncs the whole roster on a Hermes machine |
| `souls/` | Persona (SOUL.md) source files for all 10 agents |
| `templates/decision-record.md` | Format for decision records (posted to Linear as documents) |
| `decisions/` | Archive of founding decision records DR-0…DR-3 |

Not in this repo (by design): API keys, auth, chat history, and the game
itself (that lives in its own repository).

## Adding a specialist

1. Draft `souls/<role>.md` (ask the Director — it proposes hires first).
2. Add an entry to `config/roster.json`.
3. Run `python scripts/setup_roster.py`.

The Director's own hiring rule: it proposes the role, and only after you
approve does it draft the SOUL.md and tell you the fields.

## Lineage

DR-0 studio founding · DR-1 documentation protocol · DR-2 layered roster
· DR-3 Linear replaces the local board.
