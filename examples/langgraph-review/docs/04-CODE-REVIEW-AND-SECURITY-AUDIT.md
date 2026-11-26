# 04 — Code Review, Complexity Hotspots & Security Audit (`langgraph`)

[← Back to 00-INDEX.md](./00-INDEX.md) | [← 03-DEPENDENCY-AND-CALL-GRAPH.md](./03-DEPENDENCY-AND-CALL-GRAPH.md)

---

## 1. Engineering Health & Test Coverage Summary
- **Test File Ratio:** `255` test files out of `545` total files (`46.8%`).
- **Module Depth Assessment (`codebase-design`):** Top subsystem `libs/langgraph` encapsulates `103,215` LOC across `169` files.
- **Recommended Follow-up Skills:** Run `code-review`, `java-best-practice-checker`, and `security-audit` on the top complexity hotspots listed below.

---

## 2. Top 15 Complexity Hotspots (Largest Files by LOC)

| File Path | Module | Language | LOC | Primary Symbols |
| :--- | :--- | :--- | :--- | :--- |
| `libs/langgraph/tests/test_pregel.py` | `libs/langgraph` | Python | `9,977` | `test_graph_validation`, `State`, `bad_reducer` |
| `libs/langgraph/tests/test_pregel_async.py` | `libs/langgraph` | Python | `9,918` | `FaultyGetCheckpointer`, `FaultyPutCheckpointer`, `FaultyPutWritesCheckpointer` |
| `libs/langgraph/tests/test_large_cases.py` | `libs/langgraph` | Python | `6,963` | `test_invoke_two_processes_in_out_interrupt`, `test_fork_always_re_runs_nodes`, `test_conditional_state_graph` |
| `libs/langgraph/langgraph/pregel/main.py` | `libs/langgraph` | Python | `4,589` | `NodeBuilder`, `subscribe_only`, `subscribe_to` |
| `libs/langgraph/tests/test_large_cases_async.py` | `libs/langgraph` | Python | `4,049` | `AgentState`, `search_api`, `agent_parser` |
| `libs/langgraph/tests/test_time_travel.py` | `libs/langgraph` | Python | `4,003` | `State`, `test_replay_reruns_nodes_after_checkpoint`, `node_a` |
| `libs/cli/tests/unit_tests/test_config.py` | `libs/cli` | Python | `3,814` | `test_validate_config`, `test_validate_config_rejects_git_http_url_userinfo`, `test_validate_config_file_reports_source_for_git_http_url_userinfo` |
| `libs/langgraph/tests/test_time_travel_async.py` | `libs/langgraph` | Python | `3,211` | `State`, `node_a`, `node_b` |
| `libs/cli/langgraph_cli/deploy.py` | `libs/cli` | Python | `3,163` | `BuildResult`, `ById`, `ByName` |
| `libs/langgraph/tests/test_retry.py` | `libs/langgraph` | Python | `2,985` | `test_should_retry_on_single_exception`, `test_should_retry_on_sequence_of_exceptions`, `test_should_retry_on_subclass_of_exception` |
| `libs/prebuilt/tests/test_tool_node.py` | `libs/prebuilt` | Python | `2,629` | `tool1`, `tool5`, `test_tool_node_error_handling_default_invocation` |
| `libs/langgraph/langgraph/pregel/_loop.py` | `libs/langgraph` | Python | `2,222` | `DuplexStream`, `PregelLoop`, `put_writes` |
| `libs/prebuilt/tests/test_react_agent.py` | `libs/prebuilt` | Python | `2,156` | `test_no_prompt`, `test_system_message_prompt`, `test_string_prompt` |
| `libs/prebuilt/langgraph/prebuilt/tool_node.py` | `libs/prebuilt` | Python | `2,082` | `my_tool`, `is_invalid_resume`, `ToolCallRequest` |
| `libs/sdk-py/langgraph_sdk/_async/stream.py` | `libs/sdk-py` | Python | `2,037` | `InterruptPayload`, `RunModule`, `with_timeout` |
