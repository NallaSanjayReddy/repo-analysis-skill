# 03 — Dependency & Subsystem Topology (`superpowers`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 02-MODULE-CATALOG.md](./02-MODULE-CATALOG.md) | [Next: 04-CODE-REVIEW-AND-SECURITY-AUDIT.md →](./04-CODE-REVIEW-AND-SECURITY-AUDIT.md)

---

## 1. Subsystem Topology Graph

```mermaid
flowchart LR
  Core["superpowers\n(32,628 LOC)"]
  B0["tests\n65 files | 10,755 LOC"]
  Core --> B0
  L0_0("brainstorm-server")
  B0 --> L0_0
  L0_1("claude-code")
  B0 --> L0_1
  L0_2("codex-plugin-sync")
  B0 --> L0_2
  B1["docs\n31 files | 8,734 LOC"]
  Core --> B1
  L1_0("specs")
  B1 --> L1_0
  L1_1("plans")
  B1 --> L1_1
  L1_2("porting-to-a-new-harness.md")
  B1 --> L1_2
  B2["skills/writing-skills\n9 files | 2,796 LOC"]
  Core --> B2
  L2_0("references")
  B2 --> L2_0
  L2_1("writing-skills")
  B2 --> L2_1
  L2_2("extractDotBlocks")
  B2 --> L2_2
  B3["root-config\n10 files | 2,350 LOC"]
  Core --> B3
  L3_0("RELEASE-NOTES.md")
  B3 --> L3_0
  L3_1("README.md")
  B3 --> L3_1
  L3_2("CODE_OF_CONDUCT.md")
  B3 --> L3_2
  B4["scripts\n5 files | 1,384 LOC"]
  Core --> B4
  L4_0("sync-to-codex-plugin.sh")
  B4 --> L4_0
  L4_1("package-codex-plugin.sh")
  B4 --> L4_1
  L4_2("bump-version.sh")
  B4 --> L4_2
  B5["skills/brainstorming\n6 files | 1,141 LOC"]
  Core --> B5
  L5_0("brainstorming")
  B5 --> L5_0
  L5_1("scripts")
  B5 --> L5_1
  L5_2("MIN_RECONNECT_MS")
  B5 --> L5_2
```

---

## 2. Discovered External Dependencies & Build Artifacts

- `npm:ws`
