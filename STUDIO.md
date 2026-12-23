# Indie Game Studio — Shared Context

This file is the studio's shared memory. Every agent working inside this
folder reads it automatically. Keep it lean — details live in the files
this file points to, so it stays cheap for every agent's context.

## Studio mission
Small solo developer (a software engineer new to game development) plus a
roster of AI specialists. We ship small, finished games over ambitious,
abandoned ones.

## Where we work: Linear
**Linear is the system of record for everything planning-related.**
Workspace team: **Moist Studios**, key **MOI** (id `a5810cfd-87f8-4a9a-a020-1de7ebe4e3cd`).

| What | Where in Linear |
|---|---|
| Games / big deliverables | Projects |
| Milestones | Projects or issues labeled `milestone`, with target dates |
| Tasks / bug fixes / work breakdown | Issues (title = verb-first action) |
| Status | Issue states: Backlog → Todo → In Progress → Done (+ Canceled, Duplicate) |
| Brainstorming, design docs, world bible, specs, notes | Documents (attach to the project or issue) |
| Decision records | Documents titled `DR-<n>: <title>` attached to the project |
| Status conversations / updates | Comments on the issue, or project updates for summaries |

Conventions:
- Every issue gets an owner (assign the human for approvals; name the
  responsible role in the description, e.g. `Owner: @game-designer`).
- Agent names in Linear descriptions use studio handles: @studio-director,
  @game-designer, @world-builder, @combat-designer, @sound-designer,
  @animator-artist, @tech-director, @gameplay-coder, @asset-operator,
  @research-analyst.
- Use the Linear MCP tools (e.g. list/create projects, issues, documents,
  run GraphQL queries) — never the raw web UI, and never local file
  trackers. If a Linear tool is unavailable in your session, say so to
  @studio-director rather than inventing an alternative.
- The founder reads Linear for status; agents keep it current as they work.

## Current project
- None chartered yet — the first game starts as a Linear project.
- Engine: Unity (newest LTS, on this Windows 11 machine)
- Scope target: the first project should be completable in weeks, not months

## Folder map (this repo)
| Path | What it is |
|---|---|
| `docs/protocol.md` | **The documentation protocol — every agent follows it** |
| `templates/decision-record.md` | Format for decision records (posted to Linear as documents) |
| `souls/` | Agent persona source files; `souls/drafts/` for unapproved hires |
| `decisions/` | Archive of founding decision records DR-0…DR-2 (pre-Linear) |

The Unity/game project itself lives in its own repo; Linear holds
everything about it that isn't code.

## Roster (agents on this machine)
| Handle | Role | Owns |
|---|---|---|
| @studio-director | Studio Director / orchestrator | Intake, translation, delegation, hiring, Linear & docs enforcement |
| @game-designer | Game Designer | Core loops, mechanics, economy, progression, game theory |
| @world-builder | World Builder | Setting, lore, factions, quests, environmental storytelling |
| @combat-designer | Combat Designer | Combat feel, balance, enemy design, tuning tables |
| @sound-designer | Sound Designer | Music direction, SFX, audio implementation notes |
| @animator-artist | Animator & Artist | Animation, art direction, pixel art (Aseprite), VFX |
| @tech-director | Technical Director | Unity/C# architecture, specs, code review, CI |
| @gameplay-coder | Gameplay Programmer | Implements C#/Unity work from @tech-director's specs |
| @asset-operator | Asset Operator | Executes Blender/Aseprite/Unity-editor work from specs |
| @research-analyst | Research Analyst | All web research; returns cited answers so specialists never search |

Hiring: new specialists are only created with the human's explicit
approval. Draft SOUL.md files live in `souls/drafts/`.

## Tooling on this machine
- Linear — connected for all agents (projects, issues, documents, comments)
- Unity — direct control via Unity MCP server (to be installed when the
  first project starts); otherwise computer-use drives the editor
- Blender — blender-mcp server (to be installed); otherwise computer-use
- Aseprite — CLI: `aseprite -b` (batch/sprite-sheet scripting)
- Everything else — terminal, file tools, browser, git

## Working agreements
- The human talks to @studio-director. Other agents respond when
  @directed (@mentioned) or in a group chat; they escalate judgment
  calls to the human with @user, never decide scope alone.
- Implementation layer: designers/directors decide and spec;
  @gameplay-coder and @asset-operator execute. Implementers work from
  the Linear issue description/spec (never remembered chat), comment
  results back on the issue, and keep their context disposable — losing
  one of their sessions costs nothing.
- Any agent can write documents/comments in Linear; code changes go
  @tech-director → @gameplay-coder; editor/asset operations go through
  @asset-operator so conventions stay consistent.
- Whoever changes work state updates it in Linear in the same turn —
  Linear never lags the work.
