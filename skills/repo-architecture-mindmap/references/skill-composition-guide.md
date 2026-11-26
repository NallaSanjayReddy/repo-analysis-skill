# Composing `repo-architecture-mindmap` with Existing Skills

`repo-architecture-mindmap` is designed to work standalone or as the intake/visualization anchor in a multi-skill pipeline:

| Stage | Companion Skill | What It Adds |
| :--- | :--- | :--- |
| **1. Intake & Triage** | `repo-intake-and-plan` (`rigorpilot-skills`) | Classifies build, test, and runtime entrypoints before running anything |
| **2. Deep Module Design** | `codebase-design` & `improve-codebase-architecture` (`mattpocock-skills`) | Identifies shallow pass-through modules and proposes deep-module refactoring seams |
| **3. Code & JVM Audit** | `code-review` (`mattpocock-skills`) & `java-best-practice-checker` (`agentic-awesome-skills`) | Audits concurrency, memory leaks, N+1 queries, and test quality |
| **4. Security Audit** | `security-audit` (`cloudflare-skills`) & `claude-security` (`claude-plugins-official`) | Scans for injection, hardcoded secrets, auth bypasses, and dependency CVEs |
| **5. Editable Diagrams** | `drawio-skill` (`Agents365-ai/drawio-skill`) | Exports an editable `.drawio` XML diagram alongside the GIF/MP4 mind map |