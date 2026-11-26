# Repo Architecture Mind Map & Indexed Docs Skill (`repo-architecture-mindmap`)

An open-source agentic skill & plugin that reviews **any GitHub repository URL or local codebase** and generates:
1. **A Cross-Linked 5-File Markdown Knowledge Base (`docs/00-INDEX.md` → `04-CODE-REVIEW-AND-SECURITY-AUDIT.md`)** with Mermaid mind maps, module catalogs, dependency matrices, and complexity/security review findings.
2. **Visual Architecture Mind Maps (`visuals/`)** rendered automatically as:
   - **`architecture_mindmap.gif`** — Animated looping radial Mind Map (`1280 × 720`) expanding branch-by-branch from the central repository core.
   - **`architecture_mindmap.mp4`** — Full HD 24fps H.264 video (`1920 × 1080`) with smooth cubic Bézier branch growth and travelling signal pulses.
   - **`architecture_mindmap.png`** — High-resolution (`1920 × 1080`) static editorial Mind Map poster.

---

## Quick Start

### 1. Run Against Any GitHub URL or Local Path
```bash
pip install pillow imageio imageio-ffmpeg numpy

python skills/repo-architecture-mindmap/scripts/analyze_repo_and_render.py \
  --repo "https://github.com/pgvector/pgvector" \
  --output "./output-review"
```

### 2. Install as an Agent Plugin
- **Antigravity:**
  ```bash
  agy plugin install https://github.com/<your-username>/repo-architecture-mindmap-skill
  ```
- **Skills CLI (`npx skills`):**
  ```bash
  npx skills add <your-username>/repo-architecture-mindmap-skill
  ```

---

## Generated Output Structure

```text
<output-dir>/
├── docs/
│   ├── 00-INDEX.md                          # Master TOC, telemetry KPIs & Mermaid mindmap
│   ├── 01-ARCHITECTURE-OVERVIEW.md          # Language distribution & core subsystem breakdown
│   ├── 02-MODULE-CATALOG.md                 # Full module inventory (files, LOC, tests, symbols)
│   ├── 03-DEPENDENCY-AND-CALL-GRAPH.md      # Subsystem topology & external dependencies
│   ├── 04-CODE-REVIEW-AND-SECURITY-AUDIT.md # Complexity hotspots, test ratio & security audit
│   └── architecture-mindmap.json            # Intermediate Representation (IR) JSON
└── visuals/
    ├── architecture_mindmap.png             # 1920x1080 Static High-Res Mind Map
    ├── architecture_mindmap.gif             # 1280x720 Animated Looping Mind Map GIF
    └── architecture_mindmap.mp4             # 1920x1080 Full HD 24fps H.264 MP4 Video
```

---

## Bundled Open-Source Examples (`examples/`)

1. **[`examples/pgvector-review/`](./examples/pgvector-review/docs/00-INDEX.md)** — Live automated analysis of the public open-source **[`pgvector/pgvector`](https://github.com/pgvector/pgvector)** C/SQL PostgreSQL extension repository, complete with its 5-file Markdown index, `.png`, `.gif`, and `.mp4`.
2. **[`examples/ai-agent-platform-sample/`](./examples/ai-agent-platform-sample/docs/00-INDEX.md)** — Polyglot Python/TypeScript/SQL AI Agent + `pgvector` + Apache Airflow platform architecture sample with its 5-file Markdown index, `.png`, `.gif`, and `.mp4`.