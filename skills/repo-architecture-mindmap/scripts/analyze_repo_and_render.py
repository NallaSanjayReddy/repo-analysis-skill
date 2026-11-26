#!/usr/bin/env python3
"""
Repository Architecture Analyzer, 5-File Markdown Indexer & GIF/MP4 Mind Map Renderer.
Supports any local directory, GitHub repository URL, or custom JSON spec.
"""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import tempfile
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import imageio.v2 as imageio
import numpy as np

FONT_DIR = r"C:\Windows\Fonts"

def load_font(names, size):
    for name in names:
        p = os.path.join(FONT_DIR, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

LANG_EXT = {
    ".java": "Java", ".kt": "Kotlin", ".py": "Python", ".ts": "TypeScript",
    ".tsx": "TypeScript (React)", ".js": "JavaScript", ".jsx": "JavaScript (React)",
    ".go": "Go", ".rs": "Rust", ".cpp": "C++", ".c": "C", ".cs": "C#",
    ".sql": "SQL", ".xml": "XML", ".json": "JSON", ".yml": "YAML", ".yaml": "YAML",
    ".md": "Markdown", ".sh": "Shell", ".ps1": "PowerShell"
}

SKIP_DIRS = {
    ".git", "node_modules", "target", "build", "dist", "out", ".gradle",
    ".idea", ".vscode", "__pycache__", ".venv", "venv", "bin", "obj"
}

BRANCH_COLORS = [
    (234, 88, 12),   # Hot Orange
    (29, 78, 216),   # Cobalt Blue
    (5, 150, 105),   # Emerald Green
    (124, 58, 237),  # Royal Purple
    (217, 119, 6),   # Amber Gold
    (225, 29, 72),   # Crimson Rose
]

def extract_symbols(content, ext):
    symbols = []
    if ext in (".java", ".kt", ".cs"):
        for m in re.finditer(r"\b(?:class|interface|enum|record)\s+([A-Za-z_][A-Za-z0-9_]*)", content):
            symbols.append(m.group(1))
    elif ext == ".py":
        for m in re.finditer(r"^\s*(?:def|class)\s+([A-Za-z_][A-Za-z0-9_]*)", content, re.M):
            if not m.group(1).startswith("_"):
                symbols.append(m.group(1))
    elif ext in (".ts", ".tsx", ".js", ".jsx"):
        for m in re.finditer(r"\b(?:function|class|interface|type|const)\s+([A-Za-z_][A-Za-z0-9_]*)", content):
            symbols.append(m.group(1))
    return symbols[:10]

def scan_repository(repo_path: Path, repo_label: str):
    files_info = []
    lang_counter = Counter()
    lang_loc = Counter()
    module_stats = defaultdict(lambda: {"files": 0, "loc": 0, "tests": 0, "symbols": [], "subpackages": Counter(), "langs": Counter()})
    external_deps = []
    cross_imports = defaultdict(Counter)

    for root, dirs, files in os.walk(repo_path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        rel_dir = Path(root).relative_to(repo_path)
        parts = rel_dir.parts

        # Determine logical subsystem/module bucket
        if len(parts) == 0:
            mod_name = "root-config"
        elif parts[0] in ("src", "app", "libs", "packages", "modules", "skills", "services", "crates", "plugins") and len(parts) >= 2:
            mod_name = f"{parts[0]}/{parts[1]}"
        else:
            mod_name = parts[0]

        for fname in files:
            fpath = Path(root) / fname
            ext = fpath.suffix.lower()

            # Check build manifests for external dependencies
            if fname == "pom.xml":
                try:
                    txt = fpath.read_text(encoding="utf-8", errors="ignore")
                    for m in re.finditer(r"<artifactId>([^<]+)</artifactId>", txt):
                        aid = m.group(1).strip()
                        if aid not in external_deps and len(external_deps) < 35:
                            external_deps.append(f"maven:{aid}")
                except Exception:
                    pass
            elif fname == "package.json":
                try:
                    pkg = json.loads(fpath.read_text(encoding="utf-8", errors="ignore"))
                    for k in list(pkg.get("dependencies", {}).keys())[:20]:
                        external_deps.append(f"npm:{k}")
                except Exception:
                    pass
            elif fname == "requirements.txt":
                try:
                    for line in fpath.read_text(encoding="utf-8", errors="ignore").splitlines():
                        line = line.strip()
                        if line and not line.startswith("#"):
                            external_deps.append(f"pip:{re.split(r'[=<>~]', line)[0]}")
                except Exception:
                    pass

            if ext not in LANG_EXT:
                continue

            try:
                text = fpath.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue

            loc = max(1, len(text.splitlines()))
            lang = LANG_EXT[ext]
            is_test = ("test" in fname.lower() or "test" in "/".join(parts).lower())

            lang_counter[lang] += 1
            lang_loc[lang] += loc

            # If Java package structure exists inside module, capture meaningful subpackage leaf
            subpkg = None
            if ext == ".java":
                pm = re.search(r"package\s+([a-zA-Z0-9_.]+)\s*;", text)
                if pm:
                    pkg_tokens = [t for t in pm.group(1).split(".") if t not in ("com", "org", "net", "io", "app", "core", "internal", "main")]
                    subpkg = ".".join(pkg_tokens[-2:]) if len(pkg_tokens) >= 2 else (pkg_tokens[-1] if pkg_tokens else pm.group(1).split(".")[-1])
            if not subpkg:
                subpkg = parts[-1] if len(parts) > 1 else fname

            m_entry = module_stats[mod_name]
            m_entry["files"] += 1
            m_entry["loc"] += loc
            if is_test:
                m_entry["tests"] += 1
            m_entry["langs"][lang] += loc
            m_entry["subpackages"][subpkg] += loc

            syms = extract_symbols(text, ext)
            for s in syms:
                if s not in m_entry["symbols"] and len(m_entry["symbols"]) < 18:
                    m_entry["symbols"].append(s)

            files_info.append({
                "path": str(fpath.relative_to(repo_path)).replace("\\", "/"),
                "module": mod_name,
                "lang": lang,
                "loc": loc,
                "is_test": is_test,
                "symbols": syms[:5]
            })

    # Detect cross-module references by symbol/module name mentions
    mod_names = list(module_stats.keys())
    for f in files_info[:400]:
        src_mod = f["module"]
        for target_mod in mod_names:
            if target_mod != src_mod and target_mod != "root-config":
                short_t = target_mod.split("/")[-1]
                if len(short_t) > 3 and short_t in f["path"]:
                    cross_imports[src_mod][target_mod] += 1

    # Sort modules by LOC descending
    sorted_mods = sorted(module_stats.items(), key=lambda kv: kv[1]["loc"], reverse=True)

    # Build up to 6 mind-map branches
    branches = []
    for idx, (mname, mdata) in enumerate(sorted_mods[:6]):
        top_children = [k for k, _ in mdata["subpackages"].most_common(4)]
        top_syms = mdata["symbols"][:4]
        leaves = []
        for c in top_children:
            leaves.append(c)
        for s in top_syms:
            if s not in leaves and len(leaves) < 5:
                leaves.append(s)
        code_langs = {k: v for k, v in mdata["langs"].items() if k not in ("XML", "JSON", "YAML", "Markdown")}
        plang = max(code_langs.items(), key=lambda x: x[1])[0] if code_langs else (mdata["langs"].most_common(1)[0][0] if mdata["langs"] else "Config")
        branches.append({
            "name": mname,
            "files": mdata["files"],
            "loc": mdata["loc"],
            "tests": mdata["tests"],
            "primary_lang": plang,
            "leaves": leaves[:5] if leaves else ["core"]
        })

    total_files = sum(lang_counter.values())
    total_loc = sum(lang_loc.values())
    total_tests = sum(1 for f in files_info if f["is_test"])
    code_loc = {k: v for k, v in lang_loc.items() if k not in ("XML", "JSON", "YAML", "Markdown")}
    top_lang = max(code_loc.items(), key=lambda x: x[1])[0] if code_loc else (lang_loc.most_common(1)[0][0] if lang_loc else "Polyglot")

    return {
        "repo_name": repo_label,
        "total_files": total_files,
        "total_loc": total_loc,
        "total_tests": total_tests,
        "primary_language": top_lang,
        "languages": dict(lang_loc.most_common(8)),
        "language_files": dict(lang_counter.most_common(8)),
        "branches": branches,
        "all_modules": [
            {
                "name": k,
                "files": v["files"],
                "loc": v["loc"],
                "tests": v["tests"],
                "primary_lang": v["langs"].most_common(1)[0][0] if v["langs"] else "N/A",
                "symbols": v["symbols"][:8]
            }
            for k, v in sorted_mods
        ],
        "external_dependencies": external_deps[:30],
        "hotspots": sorted(files_info, key=lambda x: x["loc"], reverse=True)[:15]
    }

def write_markdown_index(data: dict, docs_dir: Path):
    docs_dir.mkdir(parents=True, exist_ok=True)
    rname = data["repo_name"]

    # Save JSON IR
    (docs_dir / "architecture-mindmap.json").write_text(json.dumps(data, indent=2), encoding="utf-8")

    # Mermaid mindmap lines
    mm_lines = ["```mermaid", "mindmap", f"  root(({rname}))"]
    for b in data["branches"]:
        safe_b = re.sub(r"[^a-zA-Z0-9_/-]", "_", b["name"])
        mm_lines.append(f"    {safe_b}")
        for lf in b["leaves"][:4]:
            safe_l = re.sub(r"[^a-zA-Z0-9_.-]", "_", lf)
            mm_lines.append(f"      {safe_l}")
    mm_lines.append("```")
    mermaid_mindmap = "\n".join(mm_lines)

    # 00-INDEX.md
    idx_md = f"""# {rname} — Architecture Knowledge Base & Mind Map Index

> **Generated by `repo-architecture-mindmap`** | Cross-linked 5-file Markdown index + Visual Mind Maps (`.png`, `.gif`, `.mp4`).

## 1. Visual Mind Map Deliverables
- **Static High-Res Mind Map (`.png`):** [`../visuals/architecture_mindmap.png`](../visuals/architecture_mindmap.png)
- **Animated Looping Mind Map (`.gif`):** [`../visuals/architecture_mindmap.gif`](../visuals/architecture_mindmap.gif)
- **Full HD 24fps Architecture Video (`.mp4`):** [`../visuals/architecture_mindmap.mp4`](../visuals/architecture_mindmap.mp4)

![{rname} Architecture Mind Map](../visuals/architecture_mindmap.png)

---

## 2. Indexed Documentation Table of Contents

| Document | Scope & Contents |
| :--- | :--- |
| **[`00-INDEX.md`](./00-INDEX.md)** | Master index, repository telemetry, visual mind map links, and Mermaid overview |
| **[`01-ARCHITECTURE-OVERVIEW.md`](./01-ARCHITECTURE-OVERVIEW.md)** | High-level system topology, language breakdown, and subsystem responsibilities |
| **[`02-MODULE-CATALOG.md`](./02-MODULE-CATALOG.md)** | Complete directory/module inventory with file counts, LOC, tests, and key classes/functions |
| **[`03-DEPENDENCY-AND-CALL-GRAPH.md`](./03-DEPENDENCY-AND-CALL-GRAPH.md)** | Build manifests, external library dependencies, and subsystem coupling graph |
| **[`04-CODE-REVIEW-AND-SECURITY-AUDIT.md`](./04-CODE-REVIEW-AND-SECURITY-AUDIT.md)** | Complexity hotspots (largest files), test coverage density, and security/guardrail audit |
| **[`architecture-mindmap.json`](./architecture-mindmap.json)** | Machine-readable Mind Map Intermediate Representation (IR) |

---

## 3. Repository Telemetry Snapshot

| Metric | Value |
| :--- | :--- |
| **Repository** | `{rname}` |
| **Total Source Files** | `{data["total_files"]:,}` |
| **Total Lines of Code (LOC)** | `{data["total_loc"]:,}` |
| **Test Files Identified** | `{data["total_tests"]:,}` |
| **Primary Language** | `{data["primary_language"]}` |
| **Top Subsystems Mapped** | `{len(data["all_modules"])}` |

---

## 4. Mermaid Architecture Mind Map

{mermaid_mindmap}
"""
    (docs_dir / "00-INDEX.md").write_text(idx_md, encoding="utf-8")

    # 01-ARCHITECTURE-OVERVIEW.md
    lang_rows = "\n".join(
        f"| **{lang}** | `{data['language_files'].get(lang, 0):,}` | `{loc:,}` | `{loc * 100.0 / max(1, data['total_loc']):.1f}%` |"
        for lang, loc in data["languages"].items()
    )
    branch_sections = "\n\n".join(
        f"### {i+1}. `{b['name']}` ({b['primary_lang']} — {b['files']} files, {b['loc']:,} LOC)\n"
        f"- **Test Files:** `{b['tests']}`\n"
        f"- **Core Components & Packages:** {', '.join(f'`{x}`' for x in b['leaves'])}"
        for i, b in enumerate(data["branches"])
    )
    arch_md = f"""# 01 — Architecture Overview (`{rname}`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [Next: 02-MODULE-CATALOG.md →](./02-MODULE-CATALOG.md)

---

## 1. Language & Code Volume Distribution

| Language | Files | Lines of Code (LOC) | Share of Codebase |
| :--- | :--- | :--- | :--- |
{lang_rows}

---

## 2. Core Architectural Subsystems (Mind Map Branches)

{branch_sections}
"""
    (docs_dir / "01-ARCHITECTURE-OVERVIEW.md").write_text(arch_md, encoding="utf-8")

    # 02-MODULE-CATALOG.md
    mod_rows = "\n".join(
        f"| `{m['name']}` | {m['primary_lang']} | `{m['files']}` | `{m['loc']:,}` | `{m['tests']}` | {', '.join(f'`{s}`' for s in m['symbols'][:5]) or '—'} |"
        for m in data["all_modules"]
    )
    cat_md = f"""# 02 — Module & Package Catalog (`{rname}`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 01-ARCHITECTURE-OVERVIEW.md](./01-ARCHITECTURE-OVERVIEW.md) | [Next: 03-DEPENDENCY-AND-CALL-GRAPH.md →](./03-DEPENDENCY-AND-CALL-GRAPH.md)

---

## Complete Module Inventory ({len(data["all_modules"])} Modules)

| Module / Directory | Primary Language | Files | LOC | Tests | Key Classes / Symbols |
| :--- | :--- | :--- | :--- | :--- | :--- |
{mod_rows}
"""
    (docs_dir / "02-MODULE-CATALOG.md").write_text(cat_md, encoding="utf-8")

    # 03-DEPENDENCY-AND-CALL-GRAPH.md
    deps_list = "\n".join(f"- `{d}`" for d in data["external_dependencies"]) or "- Standard library / local build"
    flow_lines = ["```mermaid", "flowchart LR", f"  Core[\"{rname}\\n({data['total_loc']:,} LOC)\"]"]
    for i, b in enumerate(data["branches"]):
        bid = f"B{i}"
        flow_lines.append(f"  {bid}[\"{b['name']}\\n{b['files']} files | {b['loc']:,} LOC\"]")
        flow_lines.append(f"  Core --> {bid}")
        for j, lf in enumerate(b["leaves"][:3]):
            lid = f"L{i}_{j}"
            flow_lines.append(f"  {lid}(\"{lf}\")")
            flow_lines.append(f"  {bid} --> {lid}")
    flow_lines.append("```")
    flow_mermaid = "\n".join(flow_lines)

    dep_md = f"""# 03 — Dependency & Subsystem Topology (`{rname}`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 02-MODULE-CATALOG.md](./02-MODULE-CATALOG.md) | [Next: 04-CODE-REVIEW-AND-SECURITY-AUDIT.md →](./04-CODE-REVIEW-AND-SECURITY-AUDIT.md)

---

## 1. Subsystem Topology Graph

{flow_mermaid}

---

## 2. Discovered External Dependencies & Build Artifacts

{deps_list}
"""
    (docs_dir / "03-DEPENDENCY-AND-CALL-GRAPH.md").write_text(dep_md, encoding="utf-8")

    # 04-CODE-REVIEW-AND-SECURITY-AUDIT.md
    hotspot_rows = "\n".join(
        f"| `{h['path']}` | `{h['module']}` | {h['lang']} | `{h['loc']:,}` | {', '.join(f'`{s}`' for s in h['symbols'][:3]) or '—'} |"
        for h in data["hotspots"]
    )
    test_ratio = (data["total_tests"] * 100.0 / max(1, data["total_files"]))
    rev_md = f"""# 04 — Code Review, Complexity Hotspots & Security Audit (`{rname}`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 03-DEPENDENCY-AND-CALL-GRAPH.md](./03-DEPENDENCY-AND-CALL-GRAPH.md)

---

## 1. Engineering Health & Test Coverage Summary
- **Test File Ratio:** `{data["total_tests"]}` test files out of `{data["total_files"]}` total files (`{test_ratio:.1f}%`).
- **Module Depth Assessment (`codebase-design`):** Top subsystem `{data["branches"][0]["name"] if data["branches"] else "root"}` encapsulates `{data["branches"][0]["loc"]:,}` LOC across `{data["branches"][0]["files"]}` files.
- **Recommended Follow-up Skills:** Run `code-review`, `java-best-practice-checker`, and `security-audit` on the top complexity hotspots listed below.

---

## 2. Top 15 Complexity Hotspots (Largest Files by LOC)

| File Path | Module | Language | LOC | Primary Symbols |
| :--- | :--- | :--- | :--- | :--- |
{hotspot_rows}
"""
    (docs_dir / "04-CODE-REVIEW-AND-SECURITY-AUDIT.md").write_text(rev_md, encoding="utf-8")


def draw_cubic_bezier(draw, p0, p1, p2, p3, color, width=4, progress=1.0):
    steps = 60
    max_step = max(1, int(steps * min(1.0, max(0.0, progress))))
    pts = []
    for i in range(max_step + 1):
        t = i / steps
        mt = 1.0 - t
        x = (mt**3)*p0[0] + 3*(mt**2)*t*p1[0] + 3*mt*(t**2)*p2[0] + (t**3)*p3[0]
        y = (mt**3)*p0[1] + 3*(mt**2)*t*p1[1] + 3*mt*(t**2)*p2[1] + (t**3)*p3[1]
        pts.append((x, y))
    if len(pts) >= 2:
        draw.line(pts, fill=color, width=width)
    return pts[-1] if pts else p0


def render_mindmap_frame(data: dict, active_branch: int = None, branch_progress: float = 1.0):
    W, H = 1920, 1080
    BG_PAPER = (246, 243, 236)
    GRID_COL = (232, 228, 218)
    INK = (20, 22, 25)
    WHITE = (255, 255, 255)
    MUTED = (100, 116, 139)
    COBALT = (29, 78, 216)
    ORANGE = (234, 88, 12)

    img = Image.new("RGB", (W, H), BG_PAPER)
    draw = ImageDraw.Draw(img)

    f_title  = load_font(["segoeuib.ttf", "arialbd.ttf"], 32)
    f_sub    = load_font(["consolab.ttf", "courbd.ttf"], 14)
    f_core_t = load_font(["segoeuib.ttf", "arialbd.ttf"], 28)
    f_core_s = load_font(["consolab.ttf", "courbd.ttf"], 15)
    f_btitle = load_font(["segoeuib.ttf", "arialbd.ttf"], 21)
    f_bmeta  = load_font(["consolab.ttf", "courbd.ttf"], 13)
    f_pill   = load_font(["consola.ttf", "cour.ttf"], 13)
    f_foot   = load_font(["consolab.ttf", "courbd.ttf"], 13)

    # 24px engineering grid
    for x in range(0, W, 24):
        draw.line([(x, 0), (x, H)], fill=GRID_COL, width=1)
    for y in range(0, H, 24):
        draw.line([(0, y), (W, y)], fill=GRID_COL, width=1)

    # Top Header Bar
    draw.rectangle([48, 28, W - 48, 106], fill=WHITE, outline=INK, width=3)
    draw.rectangle([48, 28, 60, 106], fill=ORANGE)
    draw.text((78, 38), f"ARCHITECTURE MIND MAP  |  {data['repo_name'].upper()}", font=f_title, fill=INK)
    meta_str = f"FILES: {data['total_files']:,}   |   LOC: {data['total_loc']:,}   |   TESTS: {data['total_tests']:,}   |   PRIMARY STACK: {data['primary_language'].upper()}"
    draw.text((78, 76), meta_str, font=f_sub, fill=COBALT)

    # Center Hub Coordinates
    cx, cy = W // 2, (H + 60) // 2
    branches = data["branches"][:6]

    # Branch target slots (3 on Left Hemisphere, 3 on Right Hemisphere)
    left_slots  = [(310, 260), (260, 560), (310, 860)]
    right_slots = [(W - 310, 260), (W - 260, 560), (W - 310, 860)]
    slots = []
    for i in range(len(branches)):
        if i % 2 == 0:
            slots.append(("L", left_slots[i // 2]))
        else:
            slots.append(("R", right_slots[i // 2]))

    # 1. Draw Bézier Connectors & Branch Cards
    card_w, card_h = 460, 185
    for idx, b in enumerate(branches):
        side, (bx, by) = slots[idx]
        b_col = BRANCH_COLORS[idx % len(BRANCH_COLORS)]

        if active_branch is not None:
            if idx > active_branch:
                # Future branch: draw faint dotted placeholder line
                p_start = (cx - 140, cy) if side == "L" else (cx + 140, cy)
                p_end   = (bx + card_w // 2, by) if side == "L" else (bx - card_w // 2, by)
                p1 = ((p_start[0] + p_end[0]) / 2, p_start[1])
                p2 = ((p_start[0] + p_end[0]) / 2, p_end[1])
                draw_cubic_bezier(draw, p_start, p1, p2, p_end, (210, 214, 220), width=2, progress=1.0)
                continue
            cur_prog = branch_progress if idx == active_branch else 1.0
            is_curr = (idx == active_branch)
        else:
            cur_prog = 1.0
            is_curr = False

        p_start = (cx - 140, cy) if side == "L" else (cx + 140, cy)
        p_end   = (bx + card_w // 2, by) if side == "L" else (bx - card_w // 2, by)
        p1 = ((p_start[0] + p_end[0]) / 2, p_start[1])
        p2 = ((p_start[0] + p_end[0]) / 2, p_end[1])

        line_col = ORANGE if is_curr else b_col
        tip = draw_cubic_bezier(draw, p_start, p1, p2, p_end, line_col, width=6 if is_curr else 4, progress=cur_prog)

        # Travelling pulse dot while growing
        if is_curr and cur_prog < 0.98:
            tx, ty = int(tip[0]), int(tip[1])
            draw.ellipse([tx - 11, ty - 11, tx + 11, ty + 11], fill=ORANGE, outline=INK, width=2)
            continue

        # Draw Branch Card once curve reaches destination
        x0, y0 = bx - card_w // 2, by - card_h // 2
        x1, y1 = x0 + card_w, y0 + card_h
        sh_col = ORANGE if is_curr else INK
        draw.rectangle([x0 + 6, y0 + 6, x1 + 6, y1 + 6], fill=sh_col)
        draw.rectangle([x0, y0, x1, y1], fill=WHITE, outline=sh_col, width=4 if is_curr else 3)
        draw.rectangle([x0, y0, x1, y0 + 10], fill=b_col)

        # Connector anchor circle
        ax, ay = int(p_end[0]), int(p_end[1])
        draw.ellipse([ax - 8, ay - 8, ax + 8, ay + 8], fill=b_col, outline=INK, width=2)

        # Branch Title & Badge
        b_title = b["name"] if len(b["name"]) <= 28 else "..." + b["name"][-25:]
        draw.text((x0 + 18, y0 + 20), b_title, font=f_btitle, fill=INK)

        meta = f"{b['primary_lang']}  |  {b['files']} files  |  {b['loc']:,} LOC"
        draw.text((x0 + 18, y0 + 50), meta, font=f_bmeta, fill=b_col)
        draw.line([(x0 + 18, y0 + 76), (x1 - 18, y0 + 76)], fill=(226, 232, 240), width=2)

        # Leaf Component Pills
        px, py = x0 + 18, y0 + 88
        for lf in b["leaves"][:5]:
            lf_txt = lf if len(lf) <= 24 else lf[:22] + ".."
            pw = int(draw.textlength(lf_txt, font=f_pill)) + 18
            ph = 26
            if px + pw > x1 - 16 and px > x0 + 18:
                px = x0 + 18
                py += ph + 6
            if py + ph <= y1 - 10:
                draw.rectangle([px, py, px + pw, py + ph], fill=(248, 250, 252), outline=(203, 213, 225), width=1)
                draw.text((px + 9, py + 4), lf_txt, font=f_pill, fill=INK)
            px += pw + 8

    # 2. Draw Central Repository Core Hub
    cw, ch = 310, 150
    cx0, cy0 = cx - cw // 2, cy - ch // 2
    cx1, cy1 = cx0 + cw, cy0 + ch
    core_active = (active_branch == -1)
    core_border = ORANGE if core_active else INK
    draw.rectangle([cx0 + 8, cy0 + 8, cx1 + 8, cy1 + 8], fill=core_border)
    draw.rectangle([cx0, cy0, cx1, cy1], fill=INK, outline=ORANGE, width=4)

    # Core Badge
    tag = "REPOSITORY CORE"
    tw = draw.textlength(tag, font=f_bmeta)
    draw.rectangle([cx - tw / 2 - 10, cy0 + 16, cx + tw / 2 + 10, cy0 + 38], fill=ORANGE)
    draw.text((cx - tw / 2, cy0 + 19), tag, font=f_bmeta, fill=WHITE)

    short_repo = data["repo_name"] if len(data["repo_name"]) <= 20 else data["repo_name"][:18] + ".."
    rw = draw.textlength(short_repo, font=f_core_t)
    draw.text((cx - rw / 2, cy0 + 50), short_repo, font=f_core_t, fill=WHITE)

    stat_line = f"{data['total_files']:,} Files  |  {data['total_loc']:,} LOC"
    sw = draw.textlength(stat_line, font=f_core_s)
    draw.text((cx - sw / 2, cy0 + 96), stat_line, font=f_core_s, fill=(147, 197, 253))

    # Footer
    draw.text((48, H - 34), "GENERATED BY REPO-ARCHITECTURE-MINDMAP SKILL  |  5-FILE MD INDEX + GIF + MP4", font=f_foot, fill=MUTED)
    r_txt = "SPEC-DRIVEN ARCHITECTURE DISCOVERY"
    rtw = draw.textlength(r_txt, font=f_foot)
    draw.text((W - 48 - rtw, H - 34), r_txt, font=f_foot, fill=COBALT)

    return img


def render_all_visuals(data: dict, visuals_dir: Path):
    visuals_dir.mkdir(parents=True, exist_ok=True)
    n_branches = len(data["branches"][:6])

    # 1. Static High-Res PNG (1920x1080)
    static_img = render_mindmap_frame(data, active_branch=None, branch_progress=1.0)
    png_path = visuals_dir / "architecture_mindmap.png"
    static_img.save(png_path, "PNG", optimize=True)

    # 2. Animated Looping GIF (1280x720)
    gif_frames = []
    # Core frame
    f_core = render_mindmap_frame(data, active_branch=-1, branch_progress=1.0).resize((1280, 720), Image.Resampling.LANCZOS)
    gif_frames.append(f_core)
    # Branch reveal frames
    for b_idx in range(n_branches):
        f_mid = render_mindmap_frame(data, active_branch=b_idx, branch_progress=0.6).resize((1280, 720), Image.Resampling.LANCZOS)
        f_end = render_mindmap_frame(data, active_branch=b_idx, branch_progress=1.0).resize((1280, 720), Image.Resampling.LANCZOS)
        gif_frames.append(f_mid)
        gif_frames.append(f_end)
    # Hold final full frame
    f_full = static_img.resize((1280, 720), Image.Resampling.LANCZOS)
    gif_frames.append(f_full)
    gif_frames.append(f_full)

    gif_path = visuals_dir / "architecture_mindmap.gif"
    gif_frames[0].save(
        gif_path,
        save_all=True,
        append_images=gif_frames[1:],
        duration=650,
        loop=0,
        optimize=True
    )

    # 3. Full HD 1920x1080 MP4 Video (24 fps via imageio-ffmpeg)
    mp4_path = visuals_dir / "architecture_mindmap.mp4"
    writer = imageio.get_writer(str(mp4_path), fps=24, codec="libx264", quality=8, pixelformat="yuv420p", macro_block_size=None)
    try:
        # Hold core for 12 frames (0.5s)
        core_arr = np.asarray(render_mindmap_frame(data, active_branch=-1, branch_progress=1.0))
        for _ in range(12):
            writer.append_data(core_arr)

        # Animate each branch growing (6 steps) and locking (8 frames)
        for b_idx in range(n_branches):
            for p in (0.25, 0.5, 0.75, 1.0):
                fr_arr = np.asarray(render_mindmap_frame(data, active_branch=b_idx, branch_progress=p))
                repeats = 2 if p < 1.0 else 8
                for _ in range(repeats):
                    writer.append_data(fr_arr)

        # Hold final complete architecture for 36 frames (1.5s)
        full_arr = np.asarray(static_img)
        for _ in range(36):
            writer.append_data(full_arr)
    finally:
        writer.close()

    return png_path, gif_path, mp4_path


def main():
    parser = argparse.ArgumentParser(description="Analyze any repository and generate indexed Markdown docs + PNG/GIF/MP4 Mind Map.")
    parser.add_argument("--repo", help="Local path or GitHub repository URL")
    parser.add_argument("--spec", help="Optional pre-built JSON spec path")
    parser.add_argument("--output", required=True, help="Output directory for docs/ and visuals/")
    args = parser.parse_args()

    out_dir = Path(args.output).resolve()
    temp_clone = None

    try:
        if args.spec:
            data = json.loads(Path(args.spec).read_text(encoding="utf-8"))
        elif args.repo:
            if args.repo.startswith(("http://", "https://", "git@")):
                temp_clone = Path(tempfile.mkdtemp(prefix="repo_mindmap_"))
                repo_label = args.repo.rstrip("/").split("/")[-1].replace(".git", "")
                subprocess.run(["git", "clone", "--depth", "1", args.repo, str(temp_clone)], check=True)
                data = scan_repository(temp_clone, repo_label)
            else:
                repo_path = Path(args.repo).resolve()
                repo_label = repo_path.name
                data = scan_repository(repo_path, repo_label)
        else:
            raise ValueError("Provide either --repo or --spec")

        docs_dir = out_dir / "docs"
        visuals_dir = out_dir / "visuals"
        write_markdown_index(data, docs_dir)
        png_p, gif_p, mp4_p = render_all_visuals(data, visuals_dir)
        print(f"SUCCESS: Generated 5 Markdown docs in {docs_dir}")
        print(f"SUCCESS: Generated PNG ({png_p.stat().st_size:,} B), GIF ({gif_p.stat().st_size:,} B), MP4 ({mp4_p.stat().st_size:,} B)")
    finally:
        if temp_clone and temp_clone.exists():
            shutil.rmtree(temp_clone, ignore_errors=True)

if __name__ == "__main__":
    main()