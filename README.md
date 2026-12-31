![Rishi Kumar Singh · AI reliability, agents and open source](./header.svg)

<p align="center">
  <a href="#quick-facts"><img alt="Open to AI/ML internships" src="https://img.shields.io/badge/Open%20to-AI%2FML%20internships-54e6ce?style=for-the-badge&amp;labelColor=101d34"></a>
  <a href="https://www.linkedin.com/in/rishi-kumar-singh-33a44936a/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-214b79?style=for-the-badge"></a>
  <a href="mailto:rishikumarsingh12cs@gmail.com"><img alt="Email Rishi" src="https://img.shields.io/badge/Email-44396d?style=for-the-badge"></a>
</p>

## About me

**I build AI tools that check their own work.** My [Self-Healing RAG Engine](https://github.com/Rishigit222/S-r-h) checks whether retrieved documents answer the question and whether the citations support the response. Its documented test run passed **42 tests in 112 seconds**. With [Veylith](https://github.com/Rishigit222/Veylith), I work on a different kind of failure. If an agent retries an action after approval has been revoked, the order of events matters. I built a verifier that replays those events and points to the first invalid step.

I work mostly in Python and TypeScript, using FalkorDB for graph retrieval, FastAPI for backend services and React for the interfaces. I've also contributed to LexCore, RegLLM and Jenkins. I'm a student at Chandigarh University in Lucknow, and I'm looking for an **AI/ML internship** where I can learn how teams test retrieval systems and agents against the problems their users actually run into.

## Quick facts

| | |
| :--- | :--- |
| **Focus** | Retrieval, AI evaluation and agent safety |
| **Current projects** | [Self-Healing RAG Engine](https://github.com/Rishigit222/S-r-h) and [Veylith](https://github.com/Rishigit222/Veylith) |
| **Open to** | AI/ML engineering internships |
| **Reach me** | [Email](mailto:rishikumarsingh12cs@gmail.com) · [LinkedIn](https://www.linkedin.com/in/rishi-kumar-singh-33a44936a/) |

[By the numbers](#by-the-numbers) · [Projects](#featured-projects) · [Open source](#open-source) · [Tech stack](#tech-stack) · [Stats](#github-stats) · [Activity](#github-activity)

## By the numbers

| Project | Result | Context |
| :--- | :--- | :--- |
| [Self-Healing RAG Engine](https://github.com/Rishigit222/S-r-h/blob/088f46f473ed04193d61fe1941c173996484831d/README.md) | **42 tests passed in 112 s** | The suite covers retrieval, guardrails and the API. |
| [Veylith](https://github.com/Rishigit222/Veylith/blob/4cad86977b396a9e932a2ae989a5bfeb7a21edbc/docs/test-report.md) | **37 tests passed** | Local backend tests for agent workflows, including approval and event ordering. |
| [ProofLoop AI](https://github.com/Rishigit222/Proof-Loop-AI/blob/e28b9a242c355def6cbf53f143239b72e7bbf26f/README.md) | **19 tests passed** | The local engine and API test run also reported 63 warnings. |
| [Graph Sentinel](https://github.com/Rishigit222/genei/blob/1845089ced2524157c19211ce9049e1ba3286865/docs/phase_7_8_verification.md) | **10 tests passed in 12.91 s** | Backend verification during phases 7 and 8. |
| [Velo](https://github.com/Rishigit222/Velo/blob/48abd963abc9ae6af9ee1393ca29bd9939fa7637/docs/live_test_results.json) | **32 passed, 2 partial** | Of 34 HTTP checks, running AI verification and fetching its results were partial. |
| [Pramaan](https://github.com/Rishigit222/pramaan/blob/a64f587845ffa00e42157f02d61bd994c14fd953/README.md) | **3 synthetic cases** | The prototype rated a local plume as a consistent association and flagged a faulty sensor case as unassessable. |
| [Open source](#open-source) | [![Merged public PRs](https://raw.githubusercontent.com/Rishigit222/Rishigit222/profile-cards/merged.svg)](https://github.com/search?q=author%3ARishigit222+is%3Apr+is%3Amerged+is%3Apublic&type=pullrequests) | All public repositories · Updated hourly. |

<sub>Each project links to its recorded results. Test counts describe individual runs. They don’t measure model accuracy or production performance.</sub>

## Featured projects

| Project | Focus | What you can do with it |
| :--- | :--- | :--- |
| [**Self-Healing RAG Engine**](https://github.com/Rishigit222/S-r-h) | Retrieval | Trace a query from the retrieved passages to the citations in the final answer. |
| [**Veylith**](https://github.com/Rishigit222/Veylith) | Agent safety | Replay a sequence of events and see when an agent should have stopped. |
| [**ProofLoop AI**](https://github.com/Rishigit222/Proof-Loop-AI) | AI evaluation | Find claims a source contradicts, review suggested edits and check them again. |
| [**Graph Sentinel**](https://github.com/Rishigit222/genei) | GraphRAG | Follow connections in a knowledge graph to find where two sources disagree. |
| [**Pramaan**](https://github.com/Rishigit222/pramaan) | Decision support | Explore a simulated spike in air pollution and decide what to measure next. |
| [**Speech Translator**](https://github.com/Rishigit222/speech-translator) | Speech processing | Speak in one language and hear the translation in another. |
| [**Velo**](https://github.com/Rishigit222/Velo) | Traceability | Compare a product’s condition at delivery and return, and see who handled it along the way. |

## Open source

[View merged pull requests on GitHub](https://github.com/search?q=author%3ARishigit222+is%3Apr+is%3Amerged&type=pullrequests)

One small change I'm glad I made was in LexCore. A document with a check date in the future can look up to date, so I added a flag to make those dates easier to spot.

- **LexCore** · [Added support for importing sections from India Code](https://github.com/esploro-group/lexcore/pull/156) and [flagged future check dates in the stale document list](https://github.com/esploro-group/lexcore/pull/151).
- **RegLLM** · [Added a local Regulus adapter for internal memos](https://github.com/esploro-group/regllm/pull/319).
- **Jenkins** · [Documented contrast checks for mood images in the Emotional Jenkins plugin](https://github.com/jenkinsci/emotional-jenkins-plugin/pull/48).

## Tech stack

| Area | Technologies | Project |
| :--- | :--- | :--- |
| **Languages** | ![Python](https://img.shields.io/badge/Python-101D34?style=flat-square&logo=python&logoColor=5EEAD4) ![TypeScript](https://img.shields.io/badge/TypeScript-101D34?style=flat-square&logo=typescript&logoColor=5EEAD4) ![C](https://img.shields.io/badge/C-101D34?style=flat-square&logo=c&logoColor=5EEAD4) | [Veylith](https://github.com/Rishigit222/Veylith) |
| **Frontend** | ![React](https://img.shields.io/badge/React-101D34?style=flat-square&logo=react&logoColor=B9ABFF) ![Next.js](https://img.shields.io/badge/Next.js-101D34?style=flat-square&logo=nextdotjs&logoColor=B9ABFF) ![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-101D34?style=flat-square&logo=tailwindcss&logoColor=B9ABFF) ![Vite](https://img.shields.io/badge/Vite-101D34?style=flat-square&logo=vite&logoColor=B9ABFF) | [Pramaan](https://github.com/Rishigit222/pramaan) |
| **Backend & APIs** | ![FastAPI](https://img.shields.io/badge/FastAPI-101D34?style=flat-square&logo=fastapi&logoColor=83D7FF) ![Pydantic](https://img.shields.io/badge/Pydantic-101D34?style=flat-square&logo=pydantic&logoColor=83D7FF) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-101D34?style=flat-square&logoColor=83D7FF) | [ProofLoop AI](https://github.com/Rishigit222/Proof-Loop-AI) |
| **Databases** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-101D34?style=flat-square&logo=postgresql&logoColor=5EEAD4) ![SQLite](https://img.shields.io/badge/SQLite-101D34?style=flat-square&logo=sqlite&logoColor=5EEAD4) ![Redis](https://img.shields.io/badge/Redis-101D34?style=flat-square&logo=redis&logoColor=5EEAD4) ![FalkorDB](https://img.shields.io/badge/FalkorDB-101D34?style=flat-square&logoColor=5EEAD4) | [Graph Sentinel](https://github.com/Rishigit222/genei) |
| **AI & retrieval** | ![GraphRAG](https://img.shields.io/badge/GraphRAG-101D34?style=flat-square&logoColor=B9ABFF) ![Claim verification](https://img.shields.io/badge/Claim%20verification-101D34?style=flat-square&logoColor=B9ABFF) ![Speech recognition](https://img.shields.io/badge/Speech%20recognition-101D34?style=flat-square&logoColor=B9ABFF) | [Speech Translator](https://github.com/Rishigit222/speech-translator) |
| **Authentication** | ![JWT](https://img.shields.io/badge/JWT-101D34?style=flat-square&logo=jsonwebtokens&logoColor=83D7FF) ![Role-based access](https://img.shields.io/badge/Role--based%20access-101D34?style=flat-square&logoColor=83D7FF) | [Velo](https://github.com/Rishigit222/Velo) |
| **Testing & tooling** | ![pytest](https://img.shields.io/badge/pytest-101D34?style=flat-square&logo=pytest&logoColor=5EEAD4) ![Docker](https://img.shields.io/badge/Docker-101D34?style=flat-square&logo=docker&logoColor=5EEAD4) ![Git](https://img.shields.io/badge/Git-101D34?style=flat-square&logo=git&logoColor=5EEAD4) ![GitHub](https://img.shields.io/badge/GitHub-101D34?style=flat-square&logo=github&logoColor=5EEAD4) | [Veylith](https://github.com/Rishigit222/Veylith) |

## GitHub stats

![GitHub contributions, merged public pull requests, stars, streaks, languages and trophies](https://raw.githubusercontent.com/Rishigit222/Rishigit222/profile-cards/stats.svg)

[All merged public PRs](https://github.com/search?q=author%3ARishigit222+is%3Apr+is%3Amerged+is%3Apublic&type=pullrequests) · [Open PRs](https://github.com/search?q=author%3ARishigit222+is%3Apr+is%3Aopen+is%3Apublic&type=pullrequests) · [Hourly refresh](https://github.com/Rishigit222/Rishigit222/actions/workflows/cards.yml)

<sub>Contributions and streaks cover the past year. Merged PRs count all public repositories. Language shares use code bytes in my public non-fork repositories.</sub>

## GitHub activity

![Rolling GitHub contribution calendar with active days and longest streak](https://raw.githubusercontent.com/Rishigit222/Rishigit222/profile-cards/activity.svg)

[Live contributions](https://github.com/Rishigit222#year-list-container) · [Explore my repositories →](https://github.com/Rishigit222?tab=repositories)

<img alt="Profile views" src="https://komarev.com/ghpvc/?username=Rishigit222&style=for-the-badge&color=245373">
