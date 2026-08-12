# RAID log — RAG API with FastAPI

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R1 | `qwen2.5:0.5b` is a very small (0.5B parameter) generation model, chosen for local speed — answer quality is noticeably weaker than a hosted model | High | Medium | Documented as a known limitation; swap `GEN_MODEL` for a larger local model (e.g. `llama3.1:8b`) or a hosted API for production use |
| R2 | Line-based chunking in `build_knowledge_base.py` and `/documents` is naive — it doesn't handle long paragraphs, sentence boundaries, or overlap | Medium | Medium | Acceptable for a short personal-profile demo; a production system needs a real text splitter (e.g. recursive character or token-based chunking) |
| R3 | No authentication on `/documents` — anyone with network access can write data under any `user_name` | High | High | Explicitly out of scope for this demo (see Project Charter); flagged as the top gap before any real deployment |
| R4 | ChromaDB runs as a local persistent client with no backup strategy | Low | Medium | Acceptable for local/demo use; would need a managed vector DB or backup job in production |

## Assumptions

| ID | Assumption | Status |
|---|---|---|
| A1 | Ollama is installed and running locally with `nomic-embed-text` and `qwen2.5:0.5b` pulled before the API starts | Confirmed — verified via manual RAG demo before building the API |
| A2 | A single flat `profile.txt` file is sufficient as the initial knowledge source | Confirmed for demo scope |
| A3 | `user_name` as a plain string is sufficient as a user identifier for the multi-user extension | Confirmed for demo scope; a real system would use a stable user ID, not a display name |

## Issues

| ID | Issue | Resolution |
|---|---|---|
| I1 | Initial manual RAG walkthrough was needed before writing any API code, to confirm retrieval and generation worked independently | Resolved — ran a manual embed/retrieve/generate cycle first, then wrote the FastAPI wrapper around it |

## Dependencies

| ID | Dependency | Notes |
|---|---|---|
| D1 | Ollama runtime | Must be running locally; API calls fail if Ollama is down |
| D2 | ChromaDB | Persisted to `./chroma_db`; deleting this folder resets the knowledge base |
| D3 | `nomic-embed-text` and `qwen2.5:0.5b` models pulled via `ollama pull` | Required before running `build_knowledge_base.py` or starting the API |
