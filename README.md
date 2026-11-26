# Repo Architecture Mind Map & Indexed Docs Skill (`repo-architecture-mindmap`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](./requirements.txt)
[![CI](https://img.shields.io/badge/Tests-Passing-10B981.svg)](./.github/workflows/ci.yml)
[![Harnesses](https://img.shields.io/badge/Harnesses-Antigravity%20%7C%20Claude%20Code%20%7C%20Codex%20%7C%20Cursor-EA580C.svg)](#installation)

An open-source agentic skill & multi-harness plugin that reviews **any GitHub repository URL or local source codebase** and automatically generates:
1. **A Cross-Linked 5-File Markdown Knowledge Base (`docs/00-INDEX.md` → `04-CODE-REVIEW-AND-SECURITY-AUDIT.md`)** with repository telemetry, Mermaid mind maps, module catalogs, dependency matrices, and complexity/security audit findings.
2. **Visual Architecture Mind Maps (`visuals/`)** rendered programmatically with cubic-Bézier curves and animated state transitions:
   - **`architecture_mindmap.gif`** — Looping animated radial Mind Map (`1280 × 720`) expanding outward branch-by-branch from the central repository core.
   - **`architecture_mindmap.mp4`** — Full HD 24fps H.264 video (`1920 × 1080`, `yuv420p`) with smooth branch growth and travelling signal pulses.
   - **`architecture_mindmap.png`** — High-resolution (`1920 × 1080`) static editorial Mind Map poster.

---

## Animated Mind Map Examples (GIF Showcase)

### 1. `langchain-ai/langgraph` (Python Monorepo — 545 Files, 215,464 LOC)
![LangGraph Animated Architecture Mind Map](./examples/langgraph-review/visuals/architecture_mindmap.gif)

### 2. `fastapi/fastapi` (Python API Framework — 2,981 Files, 395,761 LOC)
![FastAPI Animated Architecture Mind Map](./examples/fastapi-review/visuals/architecture_mindmap.gif)

### 3. `obra/superpowers` (Agentic Skills Framework)
![Superpowers Animated Architecture Mind Map](./examples/superpowers-review/visuals/architecture_mindmap.gif)

### 4. `pgvector/pgvector` (C / SQL PostgreSQL Vector Extension)
![pgvector Animated Architecture Mind Map](./examples/pgvector-review/visuals/architecture_mindmap.gif)

### 5. `ai-agent-platform-sample` (Polyglot Python / TypeScript / SQL Platform)
![AI Agent Platform Animated Architecture Mind Map](./examples/ai-agent-platform-sample/visuals/architecture_mindmap.gif)

### 6. Excalidraw-Style Animated UML Sequence & Activation Diagram (`.excalidraw` + `.gif` + `.mp4`)
![Animated UML Sequence & Activation Diagram](./examples/uml-showcase/sequence-activation/uml_sequence.gif)

### 7. Excalidraw-Style Animated UML Activity Diagram (`.excalidraw` + `.gif` + `.mp4`)
![Animated UML Activity Diagram](./examples/uml-showcase/activity-workflow/uml_activity.gif)

### 8. Excalidraw-Style Animated UML Class Diagram (`.excalidraw` + `.gif` + `.mp4`)
![Animated UML Class Diagram](./examples/uml-showcase/class-diagram/uml_class.gif)

### 9. Excalidraw-Style Animated UML State Transition Diagram / FSM (`.excalidraw` + `.gif` + `.mp4`)
![Animated UML State Transition Diagram](./examples/uml-showcase/state-transition/uml_state.gif)

### 10. Excalidraw-Style Animated Entity-Relationship Diagram / ERD (`.excalidraw` + `.gif` + `.mp4`)
![Animated ERD Database Schema Diagram](./examples/uml-showcase/erd-schema/uml_erd.gif)

---

## Installation

| Harness / Tool | Install Command |
| :--- | :--- |
| **Antigravity** | `agy plugin install https://github.com/<your-username>/repo-architecture-mindmap-skill` |
| **Claude Code** | `/plugin marketplace add <your-username>/repo-architecture-mindmap-skill` → `/plugin install repo-architecture-mindmap` |
| **Open Skills CLI** | `npx skills add <your-username>/repo-architecture-mindmap-skill` |
| **Codex / Cursor / Gemini CLI** | Copy `skills/repo-architecture-mindmap/` into `.agents/skills/` or `.cursor/skills/` |

---

## Quick Start CLI

```bash
pip install -r requirements.txt

# Analyze any public GitHub repository URL
python skills/repo-architecture-mindmap/scripts/analyze_repo_and_render.py \
  --repo "https://github.com/langchain-ai/langgraph" \
  --output "./output-review"

# Or render from a custom JSON architecture spec
python skills/repo-architecture-mindmap/scripts/analyze_repo_and_render.py \
  --spec "skills/repo-architecture-mindmap/templates/custom-mindmap-spec.json" \
  --output "./custom-review"
```

---

## Bundled Open-Source Examples (`examples/`)

| Example Repository | Tech Stack | Indexed Docs | Static PNG | Animated GIF | Full HD MP4 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph)** | Python Monorepo (`545` files, `215,464` LOC) | [00-INDEX.md](./examples/langgraph-review/docs/00-INDEX.md) | [PNG](./examples/langgraph-review/visuals/architecture_mindmap.png) | [GIF](./examples/langgraph-review/visuals/architecture_mindmap.gif) | [MP4](./examples/langgraph-review/visuals/architecture_mindmap.mp4) |
| **[`fastapi/fastapi`](https://github.com/fastapi/fastapi)** | Python API Framework (`2,981` files, `395,761` LOC) | [00-INDEX.md](./examples/fastapi-review/docs/00-INDEX.md) | [PNG](./examples/fastapi-review/visuals/architecture_mindmap.png) | [GIF](./examples/fastapi-review/visuals/architecture_mindmap.gif) | [MP4](./examples/fastapi-review/visuals/architecture_mindmap.mp4) |
| **[`obra/superpowers`](https://github.com/obra/superpowers)** | Agentic Skills Framework (`15` core skills) | [00-INDEX.md](./examples/superpowers-review/docs/00-INDEX.md) | [PNG](./examples/superpowers-review/visuals/architecture_mindmap.png) | [GIF](./examples/superpowers-review/visuals/architecture_mindmap.gif) | [MP4](./examples/superpowers-review/visuals/architecture_mindmap.mp4) |
| **[`pgvector/pgvector`](https://github.com/pgvector/pgvector)** | C / SQL Postgres Vector Extension | [00-INDEX.md](./examples/pgvector-review/docs/00-INDEX.md) | [PNG](./examples/pgvector-review/visuals/architecture_mindmap.png) | [GIF](./examples/pgvector-review/visuals/architecture_mindmap.gif) | [MP4](./examples/pgvector-review/visuals/architecture_mindmap.mp4) |
| **`ai-agent-platform-sample`** | Polyglot Python / TypeScript / SQL Custom Spec | [00-INDEX.md](./examples/ai-agent-platform-sample/docs/00-INDEX.md) | [PNG](./examples/ai-agent-platform-sample/visuals/architecture_mindmap.png) | [GIF](./examples/ai-agent-platform-sample/visuals/architecture_mindmap.gif) | [MP4](./examples/ai-agent-platform-sample/visuals/architecture_mindmap.mp4) |

---

## Repository Structure

```text
repo-architecture-mindmap-skill/
├── .antigravity-plugin/plugin.json          # Antigravity CLI manifest
├── .claude-plugin/                          # Claude Code plugin & marketplace manifests
├── .agents/plugins/marketplace.json         # Universal agents marketplace manifest
├── .codex-plugin/plugin.json                # Codex plugin manifest
├── .github/workflows/ci.yml                 # Automated CI running unittest suite
├── assets/logo.svg                          # Vector plugin icon
├── rules/AGENTS.md                          # Always-on plugin routing rules
├── skills/repo-architecture-mindmap/
│   ├── SKILL.md                             # Main skill instructions & workflow
│   ├── scripts/analyze_repo_and_render.py   # AST/module scanner + MD/PNG/GIF/MP4 engine
│   ├── references/                          # Indexing standard, visual spec & composition guide
│   └── templates/custom-mindmap-spec.json   # Ready-to-edit custom architecture JSON template
├── examples/                                # 5 complete generated examples (MD + PNG + GIF + MP4)
├── tests/test_analyze_and_render.py         # Automated unittest suite
├── GEMINI.md / AGENTS.md / CONTRIBUTING.md  # Harness & contributor guidelines
└── requirements.txt / CHANGELOG.md / LICENSE
```

## Running Tests
```bash
python -m unittest discover -s tests -v
```