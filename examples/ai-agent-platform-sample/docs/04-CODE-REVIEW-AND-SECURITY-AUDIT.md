# 04 — Code Review, Complexity Hotspots & Security Audit (`enterprise-ai-agent-platform`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 03-DEPENDENCY-AND-CALL-GRAPH.md](./03-DEPENDENCY-AND-CALL-GRAPH.md)

---

## 1. Engineering Health & Test Coverage Summary
- **Test File Ratio:** `74` test files out of `248` total files (`29.8%`).
- **Module Depth Assessment (`codebase-design`):** Top subsystem `services/agent-orchestrator` encapsulates `11,420` LOC across `58` files.
- **Recommended Follow-up Skills:** Run `code-review`, `java-best-practice-checker`, and `security-audit` on the top complexity hotspots listed below.

---

## 2. Top 15 Complexity Hotspots (Largest Files by LOC)

| File Path | Module | Language | LOC | Primary Symbols |
| :--- | :--- | :--- | :--- | :--- |
| `services/agent-orchestrator/planner_loop.py` | `services/agent-orchestrator` | Python | `640` | `AgentOrchestrator`, `run_turn_loop` |
| `services/pgvector-rag-engine/hnsw_indexer.py` | `services/pgvector-rag-engine` | Python | `510` | `PgVectorHybridStore`, `execute_rrf_search` |
| `security/guardrails-gateway/nemo_rails_check.py` | `security/guardrails-gateway` | Python | `445` | `NeMoGuardrailsMiddleware`, `check_tool_call` |
