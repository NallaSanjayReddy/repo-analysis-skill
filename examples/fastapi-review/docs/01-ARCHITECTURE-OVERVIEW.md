# 01 — Architecture Overview (`fastapi`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [Next: 02-MODULE-CATALOG.md →](./02-MODULE-CATALOG.md)

---

## 1. Language & Code Volume Distribution

| Language | Files | Lines of Code (LOC) | Share of Codebase |
| :--- | :--- | :--- | :--- |
| **Markdown** | `1,725` | `253,327` | `64.0%` |
| **Python** | `1,233` | `136,367` | `34.5%` |
| **YAML** | `14` | `5,420` | `1.4%` |
| **JavaScript** | `4` | `614` | `0.2%` |
| **Shell** | `5` | `33` | `0.0%` |

---

## 2. Core Architectural Subsystems (Mind Map Branches)

### 1. `docs` (JavaScript — 1712 files, 256,756 LOC)
- **Test Files:** `92`
- **Core Components & Packages:** `tutorial`, `advanced`, `docs`, `deployment`, `setupTermynal`

### 2. `tests` (Python — 658 files, 99,390 LOC)
- **Test Files:** `658`
- **Core Components & Packages:** `test_include_router_defaults_overrides.py`, `test_telemetry`, `test_body`, `test_form`, `forwardref_method`

### 3. `fastapi` (Python — 54 files, 23,805 LOC)
- **Test Files:** `1`
- **Core Components & Packages:** `routing.py`, `applications.py`, `param_functions.py`, `dependencies`, `FastAPI`

### 4. `docs_src` (Python — 488 files, 9,178 LOC)
- **Test Files:** `23`
- **Core Components & Packages:** `security`, `dependencies`, `query_params_str_validations`, `sql_databases`, `Item`

### 5. `scripts` (Python — 67 files, 5,983 LOC)
- **Test Files:** `43`
- **Core Components & Packages:** `data`, `docs.py`, `doc_parsing_utils.py`, `general-llm-prompt.md`, `main`

### 6. `root-config` (Markdown — 2 files, 649 LOC)
- **Test Files:** `0`
- **Core Components & Packages:** `README.md`, `.pre-commit-config.yaml`
