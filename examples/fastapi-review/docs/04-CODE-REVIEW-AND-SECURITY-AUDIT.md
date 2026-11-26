# 04 — Code Review, Complexity Hotspots & Security Audit (`fastapi`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 03-DEPENDENCY-AND-CALL-GRAPH.md](./03-DEPENDENCY-AND-CALL-GRAPH.md)

---

## 1. Engineering Health & Test Coverage Summary
- **Test File Ratio:** `817` test files out of `2981` total files (`27.4%`).
- **Module Depth Assessment (`codebase-design`):** Top subsystem `docs` encapsulates `256,756` LOC across `1712` files.
- **Recommended Follow-up Skills:** Run `code-review`, `java-best-practice-checker`, and `security-audit` on the top complexity hotspots listed below.

---

## 2. Top 15 Complexity Hotspots (Largest Files by LOC)

| File Path | Module | Language | LOC | Primary Symbols |
| :--- | :--- | :--- | :--- | :--- |
| `docs/en/docs/release-notes.md` | `docs` | Markdown | `7,973` | — |
| `tests/test_include_router_defaults_overrides.py` | `tests` | Python | `7,304` | `ResponseLevel0`, `ResponseLevel1`, `ResponseLevel2` |
| `fastapi/routing.py` | `fastapi` | Python | `6,963` | `request_response`, `websocket_session`, `wrapper` |
| `fastapi/applications.py` | `fastapi` | Python | `5,132` | `FastAPI`, `Item`, `build_middleware_stack` |
| `fastapi/param_functions.py` | `fastapi` | Python | `2,605` | `Path`, `Query`, `Header` |
| `docs/en/data/translation_reviewers.yml` | `docs` | YAML | `1,885` | — |
| `tests/test_generate_unique_id_function.py` | `tests` | Python | `1,699` | `custom_generate_unique_id`, `custom_generate_unique_id2`, `custom_generate_unique_id3` |
| `fastapi/dependencies/utils.py` | `fastapi` | Python | `1,513` | `ensure_multipart_is_installed`, `get_parameterless_sub_dependant`, `get_flat_params` |
| `tests/test_frontend.py` | `tests` | Python | `1,415` | `write_file`, `record_dependency`, `dependency` |
| `tests/test_application.py` | `tests` | Python | `1,285` | `test_get_path`, `test_swagger_ui`, `test_swagger_ui_oauth2_redirect` |
| `tests/test_request_params/test_form/test_nullable_and_defaults.py` | `tests` | Python | `1,261` | `test_empty_string_uses_default`, `Model`, `read_parameter` |
| `tests/test_router_include_context.py` | `tests` | Python | `1,162` | `dependency_a`, `dependency_b`, `dependency_c` |
| `tests/test_response_model_as_return_annotation.py` | `tests` | Python | `1,121` | `BaseUser`, `User`, `DBUser` |
| `tests/test_dependency_concurrency.py` | `tests` | Python | `948` | `semaphore_for`, `enter`, `exit` |
| `tests/test_openapi_separate_input_output_schemas.py` | `tests` | Python | `883` | `SubItem`, `Item`, `WithComputedField` |
