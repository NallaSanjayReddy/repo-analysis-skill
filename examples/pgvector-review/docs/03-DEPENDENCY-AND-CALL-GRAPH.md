# 03 — Dependency & Subsystem Topology (`pgvector`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 02-MODULE-CATALOG.md](./02-MODULE-CATALOG.md) | [Next: 04-CODE-REVIEW-AND-SECURITY-AUDIT.md →](./04-CODE-REVIEW-AND-SECURITY-AUDIT.md)

---

## 1. Subsystem Topology Graph

```mermaid
flowchart LR
  Core["pgvector\n(19,750 LOC)"]
  B0["src\n21 files | 14,387 LOC"]
  Core --> B0
  L0_0("hnswutils.c")
  B0 --> L0_0
  L0_1("vector.c")
  B0 --> L0_1
  L0_2("hnswbuild.c")
  B0 --> L0_2
  B1["sql\n43 files | 2,336 LOC"]
  Core --> B1
  L1_0("vector.sql")
  B1 --> L1_0
  L1_1("vector--0.6.2--0.7.0.sql")
  B1 --> L1_1
  L1_2("vector--0.8.6--0.8.7.sql")
  B1 --> L1_2
  B2["root-config\n3 files | 1,690 LOC"]
  Core --> B2
  L2_0("README.md")
  B2 --> L2_0
  L2_1("CHANGELOG.md")
  B2 --> L2_1
  L2_2("META.json")
  B2 --> L2_2
  B3["test\n14 files | 1,337 LOC"]
  Core --> B3
  L3_0("sql")
  B3 --> L3_0
```

---

## 2. Discovered External Dependencies & Build Artifacts

- Standard library / local build
