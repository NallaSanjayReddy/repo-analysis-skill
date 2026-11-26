# 02 — Module & Package Catalog (`langgraph`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 01-ARCHITECTURE-OVERVIEW.md](./01-ARCHITECTURE-OVERVIEW.md) | [Next: 03-DEPENDENCY-AND-CALL-GRAPH.md →](./03-DEPENDENCY-AND-CALL-GRAPH.md)

---

## Complete Module Inventory (12 Modules)

| Module / Directory | Primary Language | Files | LOC | Tests | Key Classes / Symbols |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `libs/langgraph` | Python | `169` | `103,215` | `80` | `fanout_to_subgraph`, `OverallState`, `JokeInput`, `JokeOutput`, `JokeState` |
| `libs/sdk-py` | Python | `142` | `37,900` | `83` | `bind_tools`, `State`, `echo`, `AgentState`, `search` |
| `libs/cli` | Python | `110` | `28,039` | `31` | `add_descriptions_to_schema`, `generate_schema`, `main`, `MyContextMiddleware`, `AgentContext` |
| `libs/prebuilt` | Python | `28` | `13,118` | `20` | `AgentState`, `AgentStatePydantic`, `AgentStateWithStructuredResponse`, `AgentStateWithStructuredResponsePydantic`, `create_react_agent` |
| `libs/checkpoint` | Python | `25` | `10,255` | `7` | `BaseCache`, `get`, `set`, `clear`, `InMemoryCache` |
| `libs/checkpoint-postgres` | Python | `22` | `9,678` | `12` | `AsyncPostgresSaver`, `list`, `get_tuple`, `put`, `put_writes` |
| `libs/checkpoint-sqlite` | Python | `20` | `8,119` | `11` | `SqliteCache`, `get`, `set`, `clear`, `AsyncSqliteSaver` |
| `libs/checkpoint-conformance` | Python | `19` | `3,606` | `11` | `Capability`, `DetectedCapabilities`, `from_instance`, `RegisteredCheckpointer`, `checkpointer_test` |
| `examples` | Python | `4` | `815` | `0` | `langchain_to_openai_messages`, `create_simulated_user`, `add_messages`, `SimulationState`, `create_chat_simulator` |
| `docs` | JSON | `2` | `514` | `0` | `is_allowed_llms_url`, `fetch_canonical_llms_txt`, `generate_redirects` |
| `root-config` | Markdown | `3` | `194` | `0` | — |
| `libs/sdk-js` | Markdown | `1` | `11` | `0` | — |
