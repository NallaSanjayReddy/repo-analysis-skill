# 03 — Dependency & Subsystem Topology (`langgraph`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 02-MODULE-CATALOG.md](./02-MODULE-CATALOG.md) | [Next: 04-CODE-REVIEW-AND-SECURITY-AUDIT.md →](./04-CODE-REVIEW-AND-SECURITY-AUDIT.md)

---

## 1. Subsystem Topology Graph

```mermaid
flowchart LR
  Core["langgraph\n(215,464 LOC)"]
  B0["libs/langgraph\n169 files | 103,215 LOC"]
  Core --> B0
  L0_0("tests")
  B0 --> L0_0
  L0_1("pregel")
  B0 --> L0_1
  L0_2("stream")
  B0 --> L0_2
  B1["libs/sdk-py\n142 files | 37,900 LOC"]
  Core --> B1
  L1_0("streaming")
  B1 --> L1_0
  L1_1("_async")
  B1 --> L1_1
  L1_2("_sync")
  B1 --> L1_2
  B2["libs/cli\n110 files | 28,039 LOC"]
  Core --> B2
  L2_0("langgraph_cli")
  B2 --> L2_0
  L2_1("unit_tests")
  B2 --> L2_1
  L2_2("cli")
  B2 --> L2_2
  B3["libs/prebuilt\n28 files | 13,118 LOC"]
  Core --> B3
  L3_0("tests")
  B3 --> L3_0
  L3_1("prebuilt")
  B3 --> L3_1
  L3_2("AgentState")
  B3 --> L3_2
  B4["libs/checkpoint\n25 files | 10,255 LOC"]
  Core --> B4
  L4_0("tests")
  B4 --> L4_0
  L4_1("base")
  B4 --> L4_1
  L4_2("memory")
  B4 --> L4_2
  B5["libs/checkpoint-postgres\n22 files | 9,678 LOC"]
  Core --> B5
  L5_0("postgres")
  B5 --> L5_0
  L5_1("tests")
  B5 --> L5_1
  L5_2("checkpoint-postgres")
  B5 --> L5_2
```

---

## 2. Discovered External Dependencies & Build Artifacts

- `pip:requests`
- `pip:langchain_anthropic`
- `pip:langchain_openai`
- `pip:langchain_community`
- `pip:requests`
- `pip:langchain_anthropic`
- `pip:langchain_openai`
- `pip:langchain_community`
- `npm:@langchain/core`
- `npm:@langchain/langgraph`
- `npm:@js-monorepo-example/shared`
- `npm:@langchain/core`
- `npm:@langchain/langgraph`
- `pip:langchain-core`
- `pip:-e .`
