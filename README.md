# ShipReady

**A pilot-to-production kit: is this AI assistant ready to go live for this customer?**

Point ShipReady at a customer's documents (a folder or their Notion workspace) and a few questions they care about. It builds the assistant, generates more tests, checks retrieval, faithfulness, PII leakage, prompt injection and cost, and produces two things: an engineer's report with every score, and a **one-page go-live brief** the buyer can sign off on (**SHIP / FIX-FIRST**, top risks, cost, next steps).

> 🚧 **Built in public, Dec 5, 2026 – Jan 18, 2027: one feature a day, one release every Sunday.** Nothing is shipped yet. Follow along in [ROADMAP.md](ROADMAP.md) and the [day-by-day plan](https://aiwithsubh.github.io/ai-career-os/45/).

## Why this exists
Most AI pilots never go live. MIT NANDA's *GenAI Divide* study found that of organizations evaluating enterprise AI tools, 60% evaluated, 20% reached a pilot and **5% reached production** ([report, July 2025](https://valtao.com/wp-content/uploads/2025/11/Rapport-MIT.pdf)). Quality is the #1 barrier practitioners name (32%), yet only 52% of teams run evals ([LangChain, State of Agent Engineering, June 2026](https://www.langchain.com/state-of-agent-engineering)).

ShipReady is built for the step most pilots fail: proving to the customer, with evidence, that the assistant is ready. It complements eval tools like promptfoo, ragas and Braintrust rather than replacing them.

## Roadmap
| Release | Codename | Theme | Due |
|---|---|---|---|
| v0.1.0 | **Keel** | Loads, chunks and talks to a real LLM: ShipReady Core, Smart Chunking, Folder Import, Model Connect, Structured Replies, Cost Meter | 2026-12-13 |
| v0.2.0 | **Compass** | Retrieval and a cited-answer API: Knowledge Index, Source Finder, Cited Answers, Notion Sync, Model Gateway | 2026-12-20 |
| v0.3.0 | **Sea Trials** | Live, and measured: ShipReady Cloud, Retrieval Scorecard, AI Judge, Go-Live Brief | 2026-12-27 |
| v0.4.0 | **Harbor Pilot** | Pilot-ready, with an agent and MCP: Pilot Playbook, Injection Shield, Triage Agent, ShipReady MCP | 2027-01-03 |
| v0.5.0 | **Fleet** | Orchestrated agents, a customer UI and the cloud: Vector Vault, Agent Crew, Customer Console, Night Watch | 2027-01-10 |
| v1.0.0 | **Maiden Voyage** | Launch: Quickstart, Ops Radar, PII Guard, Precision Search, ShipReady for Slack | 2027-01-17 |

Codenames follow one theme, building a ship from the keel to its maiden voyage. Each feature has a product name; issues, branches and pull requests stay technical. See [how things are named](docs/RELEASING.md#how-things-are-named).

- **[ROADMAP.md](ROADMAP.md):** shipped / shipping now / next / later, regenerated automatically from GitHub issues
- **[CHANGELOG.md](CHANGELOG.md):** what changed in each release
- **[How it ships](docs/RELEASING.md):** one issue → one pull request → merged, every day; a tagged release every Sunday

Tried it and something broke or was missing? [Open a user-feedback issue](https://github.com/aiwithsubh/shipready/issues/new?template=user-feedback.yml).

## License
MIT
