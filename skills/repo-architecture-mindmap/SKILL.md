---
name: repo-architecture-mindmap
description: Review any repo to generate indexed Markdown docs plus GIF and MP4 mind maps.
---

# Repository Architecture Mind Map & Indexed Docs Generator

Use this skill whenever the user wants to review, audit, or onboard onto **any GitHub repository URL or local source code directory** and produce:
1. **A Well-Indexed 5-File Markdown Knowledge Base (`docs/00-INDEX.md` → `04-CODE-REVIEW-AND-SECURITY-AUDIT.md`)** with Mermaid mind maps, module catalogs, dependency matrices, and code/security review findings.
2. **An Animated & Static Architecture Mind Map (`visuals/`)** rendered as:
   - **`architecture_mindmap.gif`** — Looping animated radial mind map (`1280 × 800`) that expands outward from the central repository core through each subsystem branch and leaf module.
   - **`architecture_mindmap.mp4`** — Smooth 24 fps Full HD (`1920 × 1080` H.264) architecture walkthrough video with animated Bézier branch growth and travelling signal pulses.
   - **`architecture_mindmap.png`** — High-resolution (`1920 × 1200`) static editorial mind map poster.

---

## Workflow

### Step 1: Run the Automated Analyzer & Mind Map Renderer Script
Run [scripts/analyze_repo_and_render.py](./scripts/analyze_repo_and_render.py) via `run_command` against either a local path or any GitHub URL (`https://github.com/<owner>/<repo>`):

```powershell
python "./skills/repo-architecture-mindmap/scripts/analyze_repo_and_render.py" `
  --repo "<path-or-github-url>" `
  --output "<output-directory>"
```

Or pass a custom architectural JSON specification (`--spec <path-to-json>`) when designing or overriding the mind map nodes manually.

### Step 2: Enrich the Generated 5-File Markdown Index with Existing Skills
After `analyze_repo_and_render.py` generates the baseline 5-file Markdown index and mind map visuals, enrich the analysis using your installed companion skills when deeper inspection is requested:

1. **Deep Module & Seam Critique:** Apply **`codebase-design`** and **`improve-codebase-architecture`** (`mattpocock-skills`) to evaluate module depth, interface vs. implementation complexity, and refactoring seams in `docs/01-ARCHITECTURE-OVERVIEW.md`.
2. **Two-Axis Code & Java/Spring Review:** Apply **`code-review`** (`mattpocock-skills`), **`java-best-practice-checker`** (`agentic-awesome-skills`), or **`spring-context-di-reasoning`** (`jetbrains-skills`) to enrich `docs/04-CODE-REVIEW-AND-SECURITY-AUDIT.md`.
3. **Security & Threat Modeling:** Apply **`security-audit`** (`cloudflare-skills`), **`attack-surface-analysis`** (`claude-plugins-official`), or **`java-security-audit`** (`awesome-java-security`) to document trust boundaries and CWE risks.
4. **Editable `.drawio` or 3Blue1Brown Manim Extensions (Optional):**
   - Use **`drawio-skill`** (`diagramctl.py`) if the user also wants an editable `.drawio` file.
   - Use **`manim-composer`** (`manim-skill`) if the user wants a multi-scene mathematical/algorithmic deep dive.

### Step 3: Present Deliverables
Always return clickable `file:///` links to:
- [docs/00-INDEX.md](./references/indexing-standard.md) (Master index & Table of Contents)
- `docs/01-ARCHITECTURE-OVERVIEW.md`
- `docs/02-MODULE-CATALOG.md`
- `docs/03-DEPENDENCY-AND-CALL-GRAPH.md`
- `docs/04-CODE-REVIEW-AND-SECURITY-AUDIT.md`
- `visuals/architecture_mindmap.png`
- `visuals/architecture_mindmap.gif`
- `visuals/architecture_mindmap.mp4`

---

## Reference Documentation
- [references/indexing-standard.md](./references/indexing-standard.md) — Structure and cross-linking contract for the 5-file Markdown index.
- [references/mindmap-visual-spec.md](./references/mindmap-visual-spec.md) — Signal-Paper radial mind map geometry, cubic Bézier curves, and GIF/MP4 animation pipeline.
- [references/skill-composition-guide.md](./references/skill-composition-guide.md) — How to chain this skill with `code-review`, `security-audit`, `drawio-skill`, and `manim-composer`.