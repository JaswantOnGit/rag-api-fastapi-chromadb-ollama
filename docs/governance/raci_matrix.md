# RACI matrix — RAG API with FastAPI

Since this is a solo learning project, all roles are held by the project
owner. The matrix below documents the roles as they would map onto a team
delivery, for portfolio clarity.

| Activity | Developer | Tester | Reviewer | Project Owner |
|---|---|---|---|---|
| Environment setup (Python, venv, dependencies) | R/A | I | I | I |
| Manual RAG walkthrough (retrieve/augment/generate) | R/A | C | I | I |
| Build knowledge base (`build_knowledge_base.py`) | R/A | C | I | I |
| Implement `/ask` endpoint | R/A | C | I | I |
| Implement `/documents` endpoint (multi-user) | R/A | C | I | I |
| Test endpoints via Swagger UI | C | R/A | I | I |
| Verify multi-user filtering | C | R/A | I | I |
| Governance documentation (this folder) | R/A | I | C | A |

**Legend:** R = Responsible, A = Accountable, C = Consulted, I = Informed
