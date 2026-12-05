# ShipReady

**A pilot-to-production kit: is this AI assistant ready to go live for this customer?**

Point ShipReady at a customer's documents (a folder or their Notion workspace) and a few questions they care about. It builds the assistant, generates more tests, checks retrieval, faithfulness, PII leakage, prompt injection and cost, and produces two things: an engineer's report with every score, and a **one-page go-live brief** the buyer can sign off on (**SHIP / FIX-FIRST**, top risks, cost, next steps).

> 🚧 **Built in public, Dec 5, 2026 – Jan 18, 2027: one feature a day, one release every Sunday.** Nothing is shipped yet. Follow along in [ROADMAP.md](ROADMAP.md) and the [day-by-day plan](https://aiwithsubh.github.io/ai-career-os/45/).

## Why this exists
Most AI pilots never go live. MIT NANDA's *GenAI Divide* study found that of organizations evaluating enterprise AI tools, 60% evaluated, 20% reached a pilot and **5% reached production** ([report, July 2025](https://valtao.com/wp-content/uploads/2025/11/Rapport-MIT.pdf)). Quality is the #1 barrier practitioners name (32%), yet only 52% of teams run evals ([LangChain, State of Agent Engineering, June 2026](https://www.langchain.com/state-of-agent-engineering)).

ShipReady is built for the step most pilots fail: proving to the customer, with evidence, that the assistant is ready. It complements eval tools like promptfoo, ragas and Braintrust rather than replacing them.

## Roadmap
| Release | Theme | Due |
|---|---|---|
| v0.1.0 | Loads, chunks and talks to a real LLM: project skeleton, chunking, document loading, first Gemini call, Pydantic JSON + retries + Groq fallback, cost logging | 2026-12-13 |
| v0.2.0 | Retrieval and a cited-answer API: embeddings, top-k search, FastAPI service with citations, Notion ingestion, LLM gateway (routing, fallback, circuit breaker, rate + cost limits) | 2026-12-20 |
| v0.3.0 | Live, and measured: public URL, hit@k, LLM judge, engineer report + one-page go-live brief | 2026-12-27 |
| v0.4.0 | Pilot-ready, with an agent and MCP: customer pilot demo, injection tests, triage agent on a hand-built harness, MCP server | 2027-01-03 |
| v0.5.0 | Orchestrated agents, a customer UI and the cloud: Postgres + pgvector, multi-agent orchestration, TypeScript customer UI, nightly evals on AWS | 2027-01-10 |
| v1.0.0 | Launch: docker compose + CI, traces + Streamlit ops dashboard, PII redaction, hybrid search + reranker, Slack app, fixes requested by real users | 2027-01-17 |

- **[ROADMAP.md](ROADMAP.md):** shipped / shipping now / next / later, regenerated automatically from GitHub issues
- **[CHANGELOG.md](CHANGELOG.md):** what changed in each release
- **[How it ships](docs/RELEASING.md):** one issue → one pull request → merged, every day; a tagged release every Sunday

Tried it and something broke or was missing? [Open a user-feedback issue](https://github.com/aiwithsubh/shipready/issues/new?template=user-feedback.yml).

## License
MIT
