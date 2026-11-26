# 03 — Dependency & Subsystem Topology (`enterprise-ai-agent-platform`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 02-MODULE-CATALOG.md](./02-MODULE-CATALOG.md) | [Next: 04-CODE-REVIEW-AND-SECURITY-AUDIT.md →](./04-CODE-REVIEW-AND-SECURITY-AUDIT.md)

---

## 1. Subsystem Topology Graph

```mermaid
flowchart LR
  Core["enterprise-ai-agent-platform\n(42,680 LOC)"]
  B0["services/agent-orchestrator\n58 files | 11,420 LOC"]
  Core --> B0
  L0_0("planner_loop.py")
  B0 --> L0_0
  L0_1("subagent_router.py")
  B0 --> L0_1
  L0_2("mcp_client.py")
  B0 --> L0_2
  B1["services/pgvector-rag-engine\n42 files | 8,940 LOC"]
  Core --> B1
  L1_0("hnsw_indexer.py")
  B1 --> L1_0
  L1_1("hybrid_rrf_search.sql")
  B1 --> L1_1
  L1_2("halfvec_embedder.py")
  B1 --> L1_2
  B2["workflows/airflow-dags\n34 files | 6,120 LOC"]
  Core --> B2
  L2_0("etl_embeddings_dag.py")
  B2 --> L2_0
  L2_1("eval_benchmark_dag.py")
  B2 --> L2_1
  L2_2("dataset_triggers.py")
  B2 --> L2_2
  B3["security/guardrails-gateway\n29 files | 5,380 LOC"]
  Core --> B3
  L3_0("nemo_rails_check.py")
  B3 --> L3_0
  L3_1("pii_redactor.py")
  B3 --> L3_1
  L3_2("pre_tool_git_hook.py")
  B3 --> L3_2
  B4["web/agent-studio-ui\n64 files | 8,920 LOC"]
  Core --> B4
  L4_0("ChatWorkspace.tsx")
  B4 --> L4_0
  L4_1("MindMapCanvas.tsx")
  B4 --> L4_1
  L4_2("TraceTimeline.tsx")
  B4 --> L4_2
  B5["infra/docker-k8s-deploy\n21 files | 1,900 LOC"]
  Core --> B5
  L5_0("docker-compose.yml")
  B5 --> L5_0
  L5_1("pgvector-init.sql")
  B5 --> L5_1
  L5_2("n8n-queue-worker.yaml")
  B5 --> L5_2
```

---

## 2. Discovered External Dependencies & Build Artifacts

- `pip:fastapi`
- `pip:pgvector`
- `pip:sqlalchemy`
- `pip:apache-airflow`
- `pip:nemoguardrails`
- `pip:guardrails-ai`
- `pip:markitdown`
- `npm:react`
- `npm:next`
- `npm:tailwindcss`
