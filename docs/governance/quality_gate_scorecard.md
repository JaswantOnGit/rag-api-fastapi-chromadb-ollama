# Quality gate scorecard — RAG API with FastAPI

Honest, as-run assessment — not a tutorial checklist. Gaps are called out
rather than hidden, consistent with how the rest of this portfolio is scored.

| Gate | Criteria | Result | Evidence |
|---|---|---|---|
| Retrieval accuracy | `/ask` returns context chunks genuinely relevant to the question | **Pass** | "What is my name?" retrieved the exact chunk containing the name; see `03_ask_endpoint_swagger.png` |
| Grounding | Generated answer reflects retrieved context rather than the model's own guess | **Pass** | Answer matched the stored profile fact exactly |
| Multi-user isolation | `/ask?user=X` returns only chunks belonging to user X | **Pass** | Verified with a second user ("Jordan") — `context_used` and the answer both matched only Jordan's data; see `05_multiuser_filter_verification.png` |
| Generation quality | Answers are fluent and well-formed | **Partial** | `qwen2.5:0.5b` is a 0.5B-parameter model chosen for local speed, not answer quality — responses are correct but noticeably terser and less fluent than a larger model would produce (see RAID log R1) |
| Chunking strategy | Document splitting preserves meaning and context | **Partial** | Line-based chunking works for this short profile but is not production-grade (see RAID log R2) |
| Authentication / access control | Endpoints restrict who can read or write data | **Fail** | No auth implemented — explicitly scoped out for this demo, flagged as the top gap before real deployment (see RAID log R3) |
| Documentation | README, architecture diagram, and governance artifacts present | **Pass** | This folder + root README |

## Overall gate status: **Conditional pass**

The core RAG mechanics (retrieval, grounding, multi-user filtering) work and
are verified with evidence. The two open gaps — a small generation model and
no authentication — are known trade-offs for a local learning project, not
oversights, and are the first two items in the roadmap below.
