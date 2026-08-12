# Project charter — RAG API with FastAPI

## Project overview
Build a local Retrieval-Augmented Generation (RAG) API that answers questions
using information from a personal profile document instead of relying on a
model's general training data. The API retrieves relevant context with
semantic search, augments the prompt with that context, and generates a
grounded answer — then extends the same pipeline into a multi-user AI
directory where each person's data is kept isolated.

## Business case
Generic LLM answers aren't grounded in an organization's own data and can
hallucinate. A RAG pattern — retrieve, augment, generate — is the standard
architecture for grounding AI responses in private or proprietary information,
and is directly applicable to internal knowledge bases, customer support
tools, and employee assistants. This project demonstrates that pattern
end-to-end, including the multi-tenant data isolation a real deployment would
require.

## Objectives
- Stand up a local RAG pipeline using FastAPI, ChromaDB, and Ollama
- Implement a `/ask` endpoint that retrieves context and returns a grounded answer
- Implement a `/documents` endpoint that onboards new users' data
- Enforce per-user data isolation via metadata filtering
- Verify retrieval accuracy and isolation with real test queries

## Scope

**In scope**
- Local RAG pipeline (retrieval, augmentation, generation)
- FastAPI endpoints tested via Swagger UI
- Multi-user metadata filtering in ChromaDB
- Governance documentation and screenshot evidence

**Out of scope**
- Authentication / authorization on the API
- Production deployment (containerization, hosting, HTTPS)
- Persistent user management (no user accounts, just a `user_name` field)
- Automated test suite / CI pipeline

## Stakeholders
| Role | Responsibility |
|---|---|
| Jaswant Singh | Developer, tester, and project owner |
| NextWork | Course platform providing the project brief |

## Timeline
Approximately 2–3 hours end to end: environment setup, manual RAG walkthrough,
knowledge base build, FastAPI implementation, Swagger testing, and the
multi-user extension.

## Success criteria
- `/ask` returns an answer grounded in the profile document, not a guess
- `context_used` in the response shows the actual retrieved chunks
- `/documents` successfully onboards a second user without touching the first
- Filtering by `user` on `/ask` returns only that user's data, verified by
  comparing `context_used` across two different users
