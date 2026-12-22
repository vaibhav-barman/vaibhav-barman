<a href="https://vaibhav-barman.github.io"><img src="./assets/4c02698756/hero.webp" width="100%" alt="Vaibhav Barman, AI engineer in Jaipur. A day passes over the city’s giant stone sundial, from dawn to star trails."></a>

<p align="center">
  <a href="https://vaibhav-barman.github.io"><img src="./assets/4c02698756/btn-portfolio.webp" height="40" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/vaibhavbarman/"><img src="./assets/4c02698756/btn-linkedin.webp" height="40" alt="LinkedIn"></a>
  <a href="https://vaibhav-barman.github.io/Vaibhav_Barman_Resume.pdf"><img src="./assets/4c02698756/btn-resume.webp" height="40" alt="Resume"></a>
  <a href="mailto:vaibhavbarman2609@gmail.com"><img src="./assets/4c02698756/btn-email.webp" height="40" alt="Email"></a>
</p>

I build **LLM agents, RAG pipelines and MCP servers** in Python, on local models and frontier APIs. One rule runs through all of it: a model shouldn’t grade its own homework. My agents draft, then something checkable decides whether the draft ships or goes back for another pass, with a hard limit on retries.

I’m based in Jaipur, India, and open to **remote AI engineering roles**.

<sub>That is Jaipur’s Samrat Yantra: a sundial 27 metres tall, finished in 1734 and marked down to two seconds. You don’t have to trust it, you can look at the shadow. I build agents the same way, checked against ground truth.</sub>

## Projects

<a href="https://github.com/vaibhav-barman/triagent"><img src="./assets/4c02698756/triagent.webp" width="100%" alt="Triagent: a free-hanging brass circle"></a>

<a href="https://github.com/vaibhav-barman/twelfthman"><img src="./assets/4c02698756/twelfthman.webp" width="100%" alt="TwelfthMan: a ring of twelve stone pillars"></a>

<a href="https://github.com/vaibhav-barman/blog-writing-agent"><img src="./assets/4c02698756/blog.webp" width="100%" alt="Blog Writing Agent: twelve small sundials side by side"></a>

<a href="https://github.com/vaibhav-barman/self-rag"><img src="./assets/4c02698756/selfrag.webp" width="100%" alt="Self-RAG: two bowls that map the sky"></a>

<a href="https://github.com/vaibhav-barman/corrective-rag"><img src="./assets/4c02698756/crag.webp" width="100%" alt="Corrective RAG: a dial with two faces"></a>

| | Goes in | Comes out | In numbers |
| :-- | :-- | :-- | :-- |
| [**Triagent**](https://github.com/vaibhav-barman/triagent) | A production incident | A root-cause report, and a fix that waits for a human signature | 11 of 11 changes paused for sign-off |
| [**TwelfthMan**](https://github.com/vaibhav-barman/twelfthman) | A fantasy-cricket question | A cited answer, or a team swap that waits for your click | 98.3% recall@3, 97.3% faithfulness |
| [**Blog Writing Agent**](https://github.com/vaibhav-barman/blog-writing-agent) | A topic | A cited post in about two minutes | 4 to 6 sections written in parallel |
| [**Self-RAG**](https://github.com/vaibhav-barman/self-rag) | A question about your documents | A checked answer, or an honest “not found” | 4 checks, 2 revisions at most |
| [**Corrective RAG**](https://github.com/vaibhav-barman/corrective-rag) | A question and four passages | A cited answer, weak passages replaced | Trusted above 0.7, dropped below 0.3 |

TwelfthMan has a [live demo](https://13-239-128-62.sslip.io). Triagent’s and TwelfthMan’s numbers come from their own eval sets.

## At work

**HinVox**, as AI intern at Dice 360 (part-time, September 2026 to now). A phone agent that takes diagnostic-test bookings in Hindi and Hinglish. Prices come from a plain lookup over about 7,900 rates, so the model never makes one up. Self-hosted LiveKit, 1,100+ offline tests, live in production.

**ExportReach**, as AI developer at Akarshik Creations (part-time, October 2025 to now). An outreach agent for exporters that finds and scores overseas buyers, then drafts the email. Any claim missing from the company profile gets the draft rejected, and a person approves every send. 560+ offline tests.

## More builds

- [**Glossa**](https://github.com/vaibhav-barman/Glossa) answers questions about your documents next to the passages it used. No LLM framework.
- [**LocalForge-AI**](https://github.com/vaibhav-barman/localforge-ai) is a small dev team that runs offline: spec, code, test, repair.
- [**GitCommit AI**](https://github.com/vaibhav-barman/gitcommit-ai) learns how your repo writes commits, then drafts one that passes a critic.
- [**Recovery Agent**](https://github.com/vaibhav-barman/recovery-agent) works out why a payment failed and picks what to try next.
- [**GNews MCP Server**](https://github.com/vaibhav-barman/gnews-mcp-server) gives any MCP client live news.
- [**Odyssey RAG**](https://github.com/vaibhav-barman/odyssey-rag) answers questions about Homer, scored with Recall@K and MRR.

## Toolkit

| | |
| :-- | :-- |
| **Agents** | LangGraph, LangChain, MCP, FastMCP, Ollama, Claude Code |
| **Models** | Gemini, OpenAI, Anthropic, Groq, NVIDIA NIM, Sarvam and LiveKit for voice |
| **Retrieval** | Hybrid search, reranking, semantic caching, Qdrant, Pinecone, ChromaDB, FAISS |
| **Evals** | DeepEval, LangSmith, LLM-as-judge, golden sets in CI |
| **Backend** | Python, FastAPI, Pydantic, SQLAlchemy, Alembic, PostgreSQL, Redis |
| **Cloud** | AWS, Docker, Nginx, GitHub Actions |

B.Sc. Computer Science at BITS Pilani, expected 2027. Certificates: AI Engineer Bootcamp 2026, Complete MCP Developer Guide, Mastering Ollama, Docker & Kubernetes Fundamentals (Scaler).

<img src="./profile-3d-contrib/profile-chrome.svg" width="100%" alt="My GitHub contributions as a 3D skyline">
