# UAT checklist — RAG API with FastAPI

| # | Test case | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| 1 | Knowledge base builds successfully | Run `python build_knowledge_base.py` | Chunks loaded from `profile.txt` and added to ChromaDB collection | 4 chunks loaded and added; "Knowledge base built successfully!" | ✅ Pass |
| 2 | `/ask` returns a grounded answer | `GET /ask?question=What is my name?` | Answer matches the stored profile, not a generic guess | Returned "Your name is Jaswant Singh," sourced from the retrieved chunk | ✅ Pass |
| 3 | `context_used` reflects real retrieval | Inspect the `/ask` response body | `context_used` contains the actual chunk(s) used to answer | Response included the exact profile chunk text | ✅ Pass |
| 4 | `/documents` onboards a new user | `POST /documents` with `user_name: "Jordan"` and profile content | Chunks stored and tagged with Jordan's user_name | "Added 4 chunks for user 'Jordan'." | ✅ Pass |
| 5 | Multi-user filtering isolates data | `GET /ask?question=What are their hobbies?&user=Jordan` | `context_used` and answer reflect only Jordan's data | Confirmed — hobbies matched Jordan's profile, not the original profile | ✅ Pass |
| 6 | Unfiltered `/ask` still works | `GET /ask?question=What is my name?` (no `user` param) | Falls back to searching the full collection | Returned correctly from the original profile | ✅ Pass |
| 7 | Unknown user returns empty context gracefully | `GET /ask?question=...&user=NonexistentUser` | No matching chunks; answer indicates it doesn't know | Not formally tested — flagged as a follow-up test case | ⚠️ Not tested |

## Sign-off
Core scenarios (1–6) pass with evidence in `docs/screenshots/`. Item 7 is a
known gap in test coverage, carried into the roadmap rather than silently
dropped.
