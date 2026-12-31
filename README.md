![Rishi Kumar Singh · AI reliability, agents and open source](./header.svg)

<p align="center">
  <a href="#quick-facts"><img alt="Open to AI/ML internships" src="https://img.shields.io/badge/Open%20to-AI%2FML%20internships-54e6ce?style=for-the-badge&amp;labelColor=101d34"></a>
  <a href="https://www.linkedin.com/in/rishi-kumar-singh-33a44936a/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-214b79?style=for-the-badge"></a>
  <a href="mailto:rishikumarsingh12cs@gmail.com"><img alt="Email Rishi" src="https://img.shields.io/badge/Email-44396d?style=for-the-badge"></a>
</p>

## About me

**I build tools to catch the mistakes AI agents make between steps.** An agent can have permission to send a report, fail on the first try, then retry after someone has revoked approval. I built [Veylith](https://github.com/Rishigit222/Veylith) to catch cases like that by replaying the sequence of events. Its [local backend test run](https://github.com/Rishigit222/Veylith#readme) passed **37 tests**.

I also built [ProofLoop AI](https://github.com/Rishigit222/Proof-Loop-AI) to check AI-generated claims against source documents and [Graph Sentinel](https://github.com/Rishigit222/genei) to trace conflicting evidence across a knowledge graph. I work mostly in Python and TypeScript, with FastAPI for APIs, FalkorDB for graph retrieval and React for the interfaces. Outside my own projects, I've contributed to LexCore, RegLLM and Jenkins.

I'm Rishi Kumar Singh, a student at Chandigarh University in Lucknow. I'm looking for an **AI/ML internship** where I can work on retrieval and model evaluation, and learn how teams turn failures they see in production into tests for the next release.

## Quick facts

| | |
| :--- | :--- |
| **Focus** | Agent safety, model evaluation and GraphRAG |
| **Open to** | AI/ML engineering internships |
| **Open source** | [Milestone of 21 merged PRs](#open-source) |
| **Reach me** | [Email](mailto:rishikumarsingh12cs@gmail.com) · [LinkedIn](https://www.linkedin.com/in/rishi-kumar-singh-33a44936a/) |

[Projects](#featured-projects) · [Open source](#open-source) · [Tech stack](#tech-stack) · [Stats](#github-stats) · [Activity](#github-activity)

## Featured projects

| Project | Focus | What you can do with it |
| :--- | :--- | :--- |
| [**Veylith**](https://github.com/Rishigit222/Veylith) | Agent safety | Replay a sequence of events and see when an agent should have stopped. |
| [**ProofLoop AI**](https://github.com/Rishigit222/Proof-Loop-AI) | AI evaluation | Find claims a source contradicts, review suggested edits and check them again. |
| [**Graph Sentinel**](https://github.com/Rishigit222/genei) | GraphRAG | Follow connections in a knowledge graph to find where two sources disagree. |
| [**Pramaan**](https://github.com/Rishigit222/pramaan) | Decision support | Explore a simulated spike in air pollution and decide what to measure next. |
| [**Speech Translator**](https://github.com/Rishigit222/speech-translator) | Speech processing | Speak in one language and hear the translation in another. |
| [**Velo**](https://github.com/Rishigit222/Velo) | Traceability | Compare a product’s condition at delivery and return, and see who handled it along the way. |

## Open source

**21 merged PRs** · [View pull requests on GitHub](https://github.com/search?q=author%3ARishigit222+is%3Apr+is%3Amerged&type=pullrequests)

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

![155 contributions, milestone of 21 merged PRs, 11 stars. Current streak 10 days, best 10 days. Python 44.4%, TypeScript 36.1%, CSS 7.7%, JavaScript 6.2%, HTML 4.8%, Other 0.9%.](./stats.svg)

<sub>Updated 2026-12-30 · Streaks and contributions cover the last year. Language shares use code bytes in my public non-fork repositories. Trophies highlight personal milestones.</sub>

## GitHub activity

![Public contribution snapshot from December 28, 2025 through December 30, 2026. 33 active days and a longest streak of 10 days.](./activity.svg)

[Live contributions](https://github.com/Rishigit222#year-list-container) · [Explore my repositories →](https://github.com/Rishigit222?tab=repositories)

<img alt="Profile views" src="https://komarev.com/ghpvc/?username=Rishigit222&style=for-the-badge&color=245373">
