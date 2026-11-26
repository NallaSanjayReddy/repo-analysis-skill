# 01 — Architecture Overview (`langgraph`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [Next: 02-MODULE-CATALOG.md →](./02-MODULE-CATALOG.md)

---

## 1. Language & Code Volume Distribution

| Language | Files | Lines of Code (LOC) | Share of Codebase |
| :--- | :--- | :--- | :--- |
| **Python** | `485` | `209,657` | `97.3%` |
| **JSON** | `30` | `3,712` | `1.7%` |
| **Markdown** | `16` | `1,638` | `0.8%` |
| **TypeScript** | `7` | `257` | `0.1%` |
| **YAML** | `6` | `182` | `0.1%` |
| **JavaScript** | `1` | `18` | `0.0%` |

---

## 2. Core Architectural Subsystems (Mind Map Branches)

### 1. `libs/langgraph` (Python — 169 files, 103,215 LOC)
- **Test Files:** `80`
- **Core Components & Packages:** `tests`, `pregel`, `stream`, `_internal`, `fanout_to_subgraph`

### 2. `libs/sdk-py` (Python — 142 files, 37,900 LOC)
- **Test Files:** `83`
- **Core Components & Packages:** `streaming`, `_async`, `_sync`, `tests`, `bind_tools`

### 3. `libs/cli` (Python — 110 files, 28,039 LOC)
- **Test Files:** `31`
- **Core Components & Packages:** `langgraph_cli`, `unit_tests`, `cli`, `schemas`, `add_descriptions_to_schema`

### 4. `libs/prebuilt` (Python — 28 files, 13,118 LOC)
- **Test Files:** `20`
- **Core Components & Packages:** `tests`, `prebuilt`, `AgentState`, `AgentStatePydantic`, `AgentStateWithStructuredResponse`

### 5. `libs/checkpoint` (Python — 25 files, 10,255 LOC)
- **Test Files:** `7`
- **Core Components & Packages:** `tests`, `base`, `memory`, `serde`, `BaseCache`

### 6. `libs/checkpoint-postgres` (Python — 22 files, 9,678 LOC)
- **Test Files:** `12`
- **Core Components & Packages:** `postgres`, `tests`, `checkpoint-postgres`, `AsyncPostgresSaver`, `list`
