# 01 — Architecture Overview (`pgvector`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [Next: 02-MODULE-CATALOG.md →](./02-MODULE-CATALOG.md)

---

## 1. Language & Code Volume Distribution

| Language | Files | Lines of Code (LOC) | Share of Codebase |
| :--- | :--- | :--- | :--- |
| **C** | `21` | `14,387` | `72.8%` |
| **SQL** | `57` | `3,673` | `18.6%` |
| **Markdown** | `2` | `1,641` | `8.3%` |
| **JSON** | `1` | `49` | `0.2%` |

---

## 2. Core Architectural Subsystems (Mind Map Branches)

### 1. `src` (C — 21 files, 14,387 LOC)
- **Test Files:** `0`
- **Core Components & Packages:** `hnswutils.c`, `vector.c`, `hnswbuild.c`, `halfvec.c`

### 2. `sql` (SQL — 43 files, 2,336 LOC)
- **Test Files:** `0`
- **Core Components & Packages:** `vector.sql`, `vector--0.6.2--0.7.0.sql`, `vector--0.8.6--0.8.7.sql`, `vector--0.4.4--0.5.0.sql`

### 3. `root-config` (Markdown — 3 files, 1,690 LOC)
- **Test Files:** `0`
- **Core Components & Packages:** `README.md`, `CHANGELOG.md`, `META.json`

### 4. `test` (SQL — 14 files, 1,337 LOC)
- **Test Files:** `14`
- **Core Components & Packages:** `sql`
