# 01 — Architecture Overview (`superpowers`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [Next: 02-MODULE-CATALOG.md →](./02-MODULE-CATALOG.md)

---

## 1. Language & Code Volume Distribution

| Language | Files | Lines of Code (LOC) | Share of Codebase |
| :--- | :--- | :--- | :--- |
| **Markdown** | `107` | `19,966` | `61.2%` |
| **Shell** | `53` | `9,016` | `27.6%` |
| **JavaScript** | `10` | `2,842` | `8.7%` |
| **Python** | `5` | `495` | `1.5%` |
| **TypeScript** | `1` | `158` | `0.5%` |
| **JSON** | `7` | `130` | `0.4%` |
| **YAML** | `1` | `21` | `0.1%` |

---

## 2. Core Architectural Subsystems (Mind Map Branches)

### 1. `tests` (Shell — 65 files, 10,755 LOC)
- **Test Files:** `65`
- **Core Components & Packages:** `brainstorm-server`, `claude-code`, `codex-plugin-sync`, `opencode`, `http`

### 2. `docs` (Markdown — 31 files, 8,734 LOC)
- **Test Files:** `1`
- **Core Components & Packages:** `specs`, `plans`, `porting-to-a-new-harness.md`, `README.opencode.md`

### 3. `skills/writing-skills` (JavaScript — 9 files, 2,796 LOC)
- **Test Files:** `2`
- **Core Components & Packages:** `references`, `writing-skills`, `extractDotBlocks`, `blocks`, `regex`

### 4. `root-config` (JavaScript — 10 files, 2,350 LOC)
- **Test Files:** `0`
- **Core Components & Packages:** `RELEASE-NOTES.md`, `README.md`, `CODE_OF_CONDUCT.md`, `AGENTS.md`

### 5. `scripts` (Shell — 5 files, 1,384 LOC)
- **Test Files:** `0`
- **Core Components & Packages:** `sync-to-codex-plugin.sh`, `package-codex-plugin.sh`, `bump-version.sh`, `lint-shell.sh`

### 6. `skills/brainstorming` (Shell — 6 files, 1,141 LOC)
- **Test Files:** `0`
- **Core Components & Packages:** `brainstorming`, `scripts`, `MIN_RECONNECT_MS`, `MAX_RECONNECT_MS`, `TOMBSTONE_AFTER_MS`
