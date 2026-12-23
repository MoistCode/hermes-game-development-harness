# Studio Documentation Protocol

Conversations are volatile; files and Linear are the studio's real
memory. Agents write state down as they work, not after.

1. **Linear is the system of record.** Projects, milestones, tasks, bug
   fixes, statuses, brainstorming, design docs, and decision records all
   live in Linear (team MOI — Moist Studios; conventions in STUDIO.md).
   Do not keep parallel trackers in local files or in your head.
2. **Snapshot + Detail in every doc.** Any long-form document (Linear
   document, spec, README) opens with a `## Snapshot (for humans)`
   section — terse, current, under ~15 lines — followed by
   `## Detail (for agents)`. The founder should be able to read only
   snapshots and know exactly where the studio stands.
3. **Decisions become records.** Any choice that shapes the work (scope,
   design, tooling, naming, priorities) is written as a decision record
   (format: templates/decision-record.md) and posted to Linear as a
   document titled `DR-<n>: <title>` attached to the project — *before
   the working session ends*. If it isn't written down, it didn't happen.
4. **Issues carry the work.** Break milestones into Linear issues with
   verb-first titles, an owner, and a definition of done in the
   description. Statuses: Backlog → Todo → In Progress → Done (Canceled /
   Duplicate as needed). Update the state the moment it changes; comment
   a one-line "what actually happened" on completion.
5. **Context isolation.** When delegating, point the agent at a Linear
   issue or document and the code path it needs — don't paste studio-wide
   context into a specialist's task. Specialists never search the web;
   @research-analyst does, and returns distilled, cited findings (posted
   as a document or comment where useful).
6. **Compaction recovery.** If your context was compacted, rebuild state
   from: the Linear issue you were on → the project's latest documents /
   decision records → the latest comments. Search your session history
   only as a fallback; Linear and files are primary.
7. **Agents defer to these files.** Persona files (SOUL.md) carry only
   role-specific duties; shared studio rules live here, so there is one
   source of truth and no drift between agents.
8. **Verify, then state.** Report what you actually checked (a tool
   result, a Linear state you read back) — never what you expect.
