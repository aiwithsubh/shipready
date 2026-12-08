# ShipReady roadmap

Generated from GitHub [milestones](https://github.com/aiwithsubh/shipready/milestones) and [issues](https://github.com/aiwithsubh/shipready/issues) by `scripts/update_roadmap.py`. Don't edit by hand. Release notes: [CHANGELOG.md](CHANGELOG.md).

_Last updated: 2026-12-08_

## Releases

| Version | Theme | Due | Progress |
|---|---|---|---|
| [v0.1.0](https://github.com/aiwithsubh/shipready/milestone/1) | Reliable LLM Core: Loads, chunks and talks to a real LLM | 2026-12-13 | 0/6 features |
| [v0.2.0](https://github.com/aiwithsubh/shipready/milestone/2) | Grounded RAG Engine: Retrieval and a cited-answer API | 2026-12-20 | 0/5 features |
| [v0.3.0](https://github.com/aiwithsubh/shipready/milestone/3) | Go-Live Evaluation Suite: Live, and measured | 2026-12-27 | 0/4 features |
| [v0.4.0](https://github.com/aiwithsubh/shipready/milestone/4) | Pilot-Ready Agent Toolkit: Pilot-ready, with an agent and MCP | 2027-01-03 | 0/4 features |
| [v0.5.0](https://github.com/aiwithsubh/shipready/milestone/6) | Multi-Agent Orchestration Platform: Orchestrated agents, a customer UI and the cloud | 2027-01-10 | 0/4 features |
| [v1.0.0](https://github.com/aiwithsubh/shipready/milestone/5) | Production AI Deployment Kit: Launch | 2027-01-17 | 0/5 features |

## 🚧 Shipping now (v0.1.0)

- [F01 Project setup: a uv package with tests and a clean lint](https://github.com/aiwithsubh/shipready/issues/1) (#1)
- [F02 Split documents into overlapping chunks](https://github.com/aiwithsubh/shipready/issues/2) (#2)
- [F03 Load a folder of Markdown documents](https://github.com/aiwithsubh/shipready/issues/3) (#3)
- [F04 First real LLM call with Gemini](https://github.com/aiwithsubh/shipready/issues/4) (#4)
- [F05 Structured Replies: JSON output, retries and Groq fallback](https://github.com/aiwithsubh/shipready/issues/5) (#5)
- [F06 Cost Meter: Cost estimate and structured logs per LLM call](https://github.com/aiwithsubh/shipready/issues/6) (#6)

## ⏭️ Next

- [F07 Knowledge Index: Ingest: embed chunks and save an index](https://github.com/aiwithsubh/shipready/issues/7) (#7)
- [F08 Source Finder: Retrieve the top-k relevant chunks](https://github.com/aiwithsubh/shipready/issues/8) (#8)
- [F09 Cited Answers: Your API: /health, /version and grounded answers on /ask](https://github.com/aiwithsubh/shipready/issues/9) (#9)
- [F10 Notion Sync: Ingest straight from Notion](https://github.com/aiwithsubh/shipready/issues/10) (#10)
- [F11 Model Gateway: LLM gateway: fallback routing, circuit breaker, rate limit and cost cap](https://github.com/aiwithsubh/shipready/issues/11) (#11)
- [F12 ShipReady Cloud: Deploy the API to Render (public URL)](https://github.com/aiwithsubh/shipready/issues/12) (#12)
- [F13 Retrieval Scorecard: Golden set and retrieval eval (hit@k)](https://github.com/aiwithsubh/shipready/issues/13) (#13)
- [F14 AI Judge: LLM-as-judge for faithfulness and relevance](https://github.com/aiwithsubh/shipready/issues/14) (#14)
- [F15 Go-Live Brief: SHIP / FIX-FIRST report + one-page go-live brief](https://github.com/aiwithsubh/shipready/issues/15) (#15)
- [F16 Pilot Playbook: Customer pilot demo scenario](https://github.com/aiwithsubh/shipready/issues/16) (#16)
- [F17 Injection Shield: Prompt-injection test pack](https://github.com/aiwithsubh/shipready/issues/17) (#17)
- [F18 PII Guard: PII redaction before LLM calls and logs](https://github.com/aiwithsubh/shipready/issues/18) (#18)
- [F19 Ops Radar: Trace every request + Streamlit ops dashboard](https://github.com/aiwithsubh/shipready/issues/19) (#19)
- [F20 Vector Vault: Postgres + pgvector on Neon](https://github.com/aiwithsubh/shipready/issues/20) (#20)
- [F22 Triage Agent: Triage agent on a hand-built harness](https://github.com/aiwithsubh/shipready/issues/22) (#22)
- [F23 ShipReady MCP: MCP server: ask and run_eval tools](https://github.com/aiwithsubh/shipready/issues/23) (#23)
- [F24 Quickstart: docker compose (API + database + UI) and CI](https://github.com/aiwithsubh/shipready/issues/24) (#24)
- [F27 Precision Search: Hybrid search + reranker, measured with hit@k](https://github.com/aiwithsubh/shipready/issues/27) (#27)
- [F30 ShipReady for Slack: Slack app: ask ShipReady from Slack](https://github.com/aiwithsubh/shipready/issues/32) (#32)
- [F29 Night Watch: Nightly evals on AWS Lambda + EventBridge](https://github.com/aiwithsubh/shipready/issues/34) (#34)
- [F28 Agent Crew: Multi-agent orchestration in LangGraph (supervisor + specialists)](https://github.com/aiwithsubh/shipready/issues/36) (#36)
- [F26 Customer Console: Customer demo UI in TypeScript (Next.js)](https://github.com/aiwithsubh/shipready/issues/37) (#37)

## 💡 Later (ideas, not scheduled)

- [F21 Ops dashboard (Streamlit)](https://github.com/aiwithsubh/shipready/issues/21) (#21)
- [F25 First fixes requested by real users](https://github.com/aiwithsubh/shipready/issues/25) (#25)
- [Model-swap comparison (same eval set on two models, score diff)](https://github.com/aiwithsubh/shipready/issues/26) (#26)
- [GitHub Action: run ShipReady on every pull request](https://github.com/aiwithsubh/shipready/issues/28) (#28)
- [More model providers (Claude, OpenAI, local Ollama)](https://github.com/aiwithsubh/shipready/issues/29) (#29)
- [Versioned eval datasets](https://github.com/aiwithsubh/shipready/issues/30) (#30)
- [Multi-tenant API keys and per-key usage limits](https://github.com/aiwithsubh/shipready/issues/31) (#31)
- [PDF and HTML document ingestion](https://github.com/aiwithsubh/shipready/issues/33) (#33)
- [Incremental ingestion (skip files that haven't changed)](https://github.com/aiwithsubh/shipready/issues/35) (#35)

## ✅ Shipped

_Nothing shipped yet._
