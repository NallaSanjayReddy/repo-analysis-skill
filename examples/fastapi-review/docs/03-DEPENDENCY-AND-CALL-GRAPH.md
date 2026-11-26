# 03 — Dependency & Subsystem Topology (`fastapi`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 02-MODULE-CATALOG.md](./02-MODULE-CATALOG.md) | [Next: 04-CODE-REVIEW-AND-SECURITY-AUDIT.md →](./04-CODE-REVIEW-AND-SECURITY-AUDIT.md)

---

## 1. Subsystem Topology Graph

```mermaid
flowchart LR
  Core["fastapi\n(395,761 LOC)"]
  B0["docs\n1712 files | 256,756 LOC"]
  Core --> B0
  L0_0("tutorial")
  B0 --> L0_0
  L0_1("advanced")
  B0 --> L0_1
  L0_2("docs")
  B0 --> L0_2
  B1["tests\n658 files | 99,390 LOC"]
  Core --> B1
  L1_0("test_include_router_defaults_overrides.py")
  B1 --> L1_0
  L1_1("test_telemetry")
  B1 --> L1_1
  L1_2("test_body")
  B1 --> L1_2
  B2["fastapi\n54 files | 23,805 LOC"]
  Core --> B2
  L2_0("routing.py")
  B2 --> L2_0
  L2_1("applications.py")
  B2 --> L2_1
  L2_2("param_functions.py")
  B2 --> L2_2
  B3["docs_src\n488 files | 9,178 LOC"]
  Core --> B3
  L3_0("security")
  B3 --> L3_0
  L3_1("dependencies")
  B3 --> L3_1
  L3_2("query_params_str_validations")
  B3 --> L3_2
  B4["scripts\n67 files | 5,983 LOC"]
  Core --> B4
  L4_0("data")
  B4 --> L4_0
  L4_1("docs.py")
  B4 --> L4_1
  L4_2("doc_parsing_utils.py")
  B4 --> L4_2
  B5["root-config\n2 files | 649 LOC"]
  Core --> B5
  L5_0("README.md")
  B5 --> L5_0
  L5_1(".pre-commit-config.yaml")
  B5 --> L5_1
```

---

## 2. Discovered External Dependencies & Build Artifacts

- Standard library / local build
