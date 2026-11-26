# 04 — Code Review, Complexity Hotspots & Security Audit (`superpowers`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 03-DEPENDENCY-AND-CALL-GRAPH.md](./03-DEPENDENCY-AND-CALL-GRAPH.md)

---

## 1. Engineering Health & Test Coverage Summary
- **Test File Ratio:** `70` test files out of `184` total files (`38.0%`).
- **Module Depth Assessment (`codebase-design`):** Top subsystem `tests` encapsulates `10,755` LOC across `65` files.
- **Recommended Follow-up Skills:** Run `code-review`, `java-best-practice-checker`, and `security-audit` on the top complexity hotspots listed below.

---

## 2. Top 15 Complexity Hotspots (Largest Files by LOC)

| File Path | Module | Language | LOC | Primary Symbols |
| :--- | :--- | :--- | :--- | :--- |
| `RELEASE-NOTES.md` | `root-config` | Markdown | `1,611` | — |
| `skills/writing-skills/references/anthropic-best-practices.md` | `skills/writing-skills` | Markdown | `1,150` | — |
| `docs/plans/2025-11-22-opencode-support-implementation.md` | `docs` | Markdown | `1,095` | — |
| `docs/porting-to-a-new-harness.md` | `docs` | Markdown | `850` | — |
| `tests/claude-code/test-sdd-workspace.sh` | `tests` | Shell | `838` | — |
| `tests/codex-plugin-sync/test-sync-to-codex-plugin.sh` | `tests` | Shell | `786` | — |
| `docs/plans/2025-11-28-skills-improvements-from-user-feedback.md` | `docs` | Markdown | `711` | — |
| `tests/brainstorm-server/server.test.js` | `tests` | JavaScript | `656` | `http`, `WebSocket`, `fs` |
| `docs/plans/2026-01-17-visual-brainstorming.md` | `docs` | Markdown | `571` | — |
| `docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace-eval-results.md` | `docs` | Markdown | `543` | — |
| `docs/superpowers/specs/2026-08-27-diagnosing-superpowers-design.md` | `docs` | Markdown | `532` | — |
| `tests/brainstorm-server/lifecycle.test.js` | `tests` | JavaScript | `515` | `WebSocket`, `fs`, `path` |
| `scripts/sync-to-codex-plugin.sh` | `scripts` | Shell | `472` | — |
| `tests/hooks/test-session-start.sh` | `tests` | Shell | `412` | — |
| `tests/brainstorm-server/ws-protocol.test.js` | `tests` | JavaScript | `407` | `assert`, `crypto`, `path` |
