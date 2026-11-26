# 01 — Architecture Overview (`enterprise-ai-agent-platform`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [Next: 02-MODULE-CATALOG.md →](./02-MODULE-CATALOG.md)

---

## 1. Language & Code Volume Distribution

| Language | Files | Lines of Code (LOC) | Share of Codebase |
| :--- | :--- | :--- | :--- |
| **Python** | `132` | `24,800` | `58.1%` |
| **TypeScript (React)** | `68` | `11,200` | `26.2%` |
| **SQL** | `18` | `3,400` | `8.0%` |
| **YAML** | `16` | `1,980` | `4.6%` |
| **Markdown** | `14` | `1,300` | `3.0%` |

---

## 2. Core Architectural Subsystems (Mind Map Branches)

### 1. `services/agent-orchestrator` (Python — 58 files, 11,420 LOC)
- **Test Files:** `22`
- **Core Components & Packages:** `planner_loop.py`, `subagent_router.py`, `mcp_client.py`, `tool_registry.py`, `session_state.py`

### 2. `services/pgvector-rag-engine` (Python / SQL — 42 files, 8,940 LOC)
- **Test Files:** `16`
- **Core Components & Packages:** `hnsw_indexer.py`, `hybrid_rrf_search.sql`, `halfvec_embedder.py`, `chunk_ingestor.py`, `markitdown_loader.py`

### 3. `workflows/airflow-dags` (Python — 34 files, 6,120 LOC)
- **Test Files:** `12`
- **Core Components & Packages:** `etl_embeddings_dag.py`, `eval_benchmark_dag.py`, `dataset_triggers.py`, `deferrable_sensors.py`

### 4. `security/guardrails-gateway` (Python — 29 files, 5,380 LOC)
- **Test Files:** `14`
- **Core Components & Packages:** `nemo_rails_check.py`, `pii_redactor.py`, `pre_tool_git_hook.py`, `jwt_auth_filter.py`

### 5. `web/agent-studio-ui` (TypeScript (React) — 64 files, 8,920 LOC)
- **Test Files:** `8`
- **Core Components & Packages:** `ChatWorkspace.tsx`, `MindMapCanvas.tsx`, `TraceTimeline.tsx`, `ApprovalModal.tsx`

### 6. `infra/docker-k8s-deploy` (YAML — 21 files, 1,900 LOC)
- **Test Files:** `2`
- **Core Components & Packages:** `docker-compose.yml`, `pgvector-init.sql`, `n8n-queue-worker.yaml`, `prometheus-slo.yaml`
