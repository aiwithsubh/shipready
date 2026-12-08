# ShipReady

**A pilot-to-production kit: is this AI assistant ready to go live for this customer?**

Point ShipReady at a customer's documents (a folder or their Notion workspace) and a few questions they care about. It builds the assistant, generates more tests, checks retrieval, faithfulness, PII leakage, prompt injection and cost, and produces two things: an engineer's report with every score, and a **one-page go-live brief** the buyer can sign off on (**SHIP / FIX-FIRST**, top risks, cost, next steps).

> 🚧 **Built in public, Dec 5, 2026 – Jan 21, 2027: one feature a day, one release a week, run like a customer engagement.** Nothing is shipped yet. Follow along in [ROADMAP.md](ROADMAP.md) and the [day-by-day plan](https://aiwithsubh.github.io/ai-career-os/45/).

## Why this exists
Most AI pilots never go live. MIT NANDA's *GenAI Divide* study found that of organizations evaluating enterprise AI tools, 60% evaluated, 20% reached a pilot and **5% reached production** ([report, July 2025](https://valtao.com/wp-content/uploads/2025/11/Rapport-MIT.pdf)). Quality is the #1 barrier practitioners name (32%), yet only 52% of teams run evals ([LangChain, State of Agent Engineering, June 2026](https://www.langchain.com/state-of-agent-engineering)).

ShipReady is built for the step most pilots fail: proving to the customer, with evidence, that the assistant is ready. It complements eval tools like promptfoo, ragas and Braintrust rather than replacing them.

## Roadmap
| Release | Name | What ships | Due |
|---|---|---|---|
| v0.1.0 | **AI Document Pipeline** | project skeleton, chunking, document loading, first Gemini call | 2026-12-13 |
| v0.2.0 | **Reliable LLM Core** | validated JSON + retries + Groq fallback, cost per call, embeddings index, top-k retrieval | 2026-12-20 |
| v0.3.0 | **Grounded RAG Engine** | cited-answer API, Notion ingestion, LLM gateway (routing, fallback, circuit breaker, cost cap), public URL | 2026-12-27 |
| v0.4.0 | **Go-Live Evaluation Suite** | hit@k, LLM judge, engineer report + go-live brief, customer pilot | 2027-01-03 |
| v0.5.0 | **Pilot-Ready Agent Toolkit** | prompt-injection tests, triage agent on a hand-built harness, MCP server, Postgres + pgvector | 2027-01-10 |
| v1.0.0 | **Production AI Deployment Kit** | multi-agent orchestration (LangGraph), TypeScript customer UI, nightly evals on AWS, docker compose + CI, tracing + Streamlit ops dashboard, PII redaction, hybrid search + reranker, Slack app | 2027-01-21 |

**Customer pilots (simulated):** ShipReady is built as if deployed for two fictional customers, each a swappable "pack" of documents, golden questions, PII patterns and attacks: **Kestrel Bank**, built on public-domain [CFPB](https://www.consumerfinance.gov/ask-cfpb/) consumer-banking pages and [banking77](https://huggingface.co/datasets/PolyAI/banking77)'s customer questions (CC BY 4.0, PolyAI), and from 17 Jan **Larkspur Health**, built on public-domain [MedlinePlus](https://medlineplus.gov/) health topic summaries. Every feature arrives as a ticket from the customer or the engineering manager. See [how things are named](docs/RELEASING.md#how-things-are-named).

- **[ROADMAP.md](ROADMAP.md):** shipped / shipping now / next / later, regenerated automatically from GitHub issues
- **[CHANGELOG.md](CHANGELOG.md):** what changed in each release
- **[How it ships](docs/RELEASING.md):** one issue → one pull request → merged, every day; a tagged release every Sunday

Tried it and something broke or was missing? [Open a user-feedback issue](https://github.com/aiwithsubh/shipready/issues/new?template=user-feedback.yml).

## License
MIT
