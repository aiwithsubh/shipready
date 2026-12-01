# ShipReady

**A pilot-to-production kit: is this AI assistant ready to go live for this customer?**

Point ShipReady at a customer's documents (a folder or their Notion workspace) and a few questions they care about. It builds the assistant, generates more tests, checks retrieval, faithfulness, PII leakage, prompt injection and cost, and produces two things: an engineer's report with every score, and a **one-page go-live brief** the buyer can sign off on (**SHIP / FIX-FIRST**, top risks, cost, next steps).

> 🚧 **Built in public, Dec 2, 2026 – Jan 10, 2027: one feature a day, one release a week.** Nothing is shipped yet. Follow along in [ROADMAP.md](ROADMAP.md) and the [day-by-day plan](https://aiwithsubh.github.io/ai-career-os/).

## Why this exists
Most AI pilots never go live. MIT NANDA's *GenAI Divide* study found that of organizations evaluating enterprise AI tools, 60% evaluated, 20% reached a pilot and **5% reached production** ([report, July 2025](https://valtao.com/wp-content/uploads/2025/11/Rapport-MIT.pdf)). Quality is the #1 barrier practitioners name (32%), yet only 52% of teams run evals ([LangChain, State of Agent Engineering, June 2026](https://www.langchain.com/state-of-agent-engineering)).

ShipReady is built for the step most pilots fail: proving to the customer, with evidence, that the assistant is ready. It complements eval tools like promptfoo, ragas and Braintrust rather than replacing them.

## Roadmap
| Release | Theme | Due |
|---|---|---|
| v0.1.0 | Loads and chunks your documents: project skeleton, document loading, chunking | 2026-12-06 |
| v0.2.0 | Talks to a real LLM, reliably, and retrieves from scratch: first Gemini call, Pydantic JSON, retries + Groq fallback, cost logging, embeddings, top-k search | 2026-12-13 |
| v0.3.0 | Cited answers, live on the internet: FastAPI service, Notion ingestion, rate + cost limits, public URL | 2026-12-20 |
| v0.4.0 | Evals and the ship-readiness report: hit@k, LLM judge, engineer report + one-page go-live brief, customer pilot demo, injection tests | 2026-12-27 |
| v0.5.0 | Guardrails and production data: PII redaction, traces, Postgres + pgvector | 2027-01-03 |
| v1.0.0 | Launch: ops dashboard, triage agent, MCP server, public dashboard + docker compose, fixes requested by real users, system-design notes | 2027-01-10 |

- **[ROADMAP.md](ROADMAP.md):** shipped / shipping now / next / later, regenerated automatically from GitHub issues
- **[CHANGELOG.md](CHANGELOG.md):** what changed in each release
- **[How it ships](docs/RELEASING.md):** one issue → one pull request → merged, every day; a tagged release every Sunday

Tried it and something broke or was missing? [Open a user-feedback issue](https://github.com/aiwithsubh/shipready/issues/new?template=user-feedback.yml).

## License
MIT
