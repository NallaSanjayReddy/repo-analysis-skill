# 02 — Module & Package Catalog (`enterprise-ai-agent-platform`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 01-ARCHITECTURE-OVERVIEW.md](./01-ARCHITECTURE-OVERVIEW.md) | [Next: 03-DEPENDENCY-AND-CALL-GRAPH.md →](./03-DEPENDENCY-AND-CALL-GRAPH.md)

---

## Complete Module Inventory (5 Modules)

| Module / Directory | Primary Language | Files | LOC | Tests | Key Classes / Symbols |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `services/agent-orchestrator` | Python | `58` | `11,420` | `22` | `AgentOrchestrator`, `SubagentRouter`, `MCPClientPool`, `ToolExecutionGuard` |
| `services/pgvector-rag-engine` | Python / SQL | `42` | `8,940` | `16` | `PgVectorHybridStore`, `HalfVecEmbedder`, `RRFQueryBuilder`, `MarkItDownIngestor` |
| `web/agent-studio-ui` | TypeScript (React) | `64` | `8,920` | `8` | `ChatWorkspace`, `MindMapCanvas`, `TraceTimeline`, `SkillSelector` |
| `workflows/airflow-dags` | Python | `34` | `6,120` | `12` | `etl_customer_embeddings`, `nightly_eval_suite`, `DatasetOutletTrigger` |
| `security/guardrails-gateway` | Python | `29` | `5,380` | `14` | `NeMoGuardrailsMiddleware`, `DetectPIIValidator`, `GitSafetyHook` |
