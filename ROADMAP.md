# ShipReady roadmap

Generated from GitHub [milestones](https://github.com/aiwithsubh/shipready/milestones) and [issues](https://github.com/aiwithsubh/shipready/issues) by `scripts/update_roadmap.py`. Don't edit by hand. Release notes: [CHANGELOG.md](CHANGELOG.md).

_Last updated: 2026-12-01_

## Releases

| Version | Theme | Due | Progress |
|---|---|---|---|
| [v0.1.0](https://github.com/aiwithsubh/shipready/milestone/1) | Loads and chunks your documents | 2026-12-06 | 0/6 features |
| [v0.2.0](https://github.com/aiwithsubh/shipready/milestone/2) | Talks to a real LLM, reliably, and retrieves from scratch | 2026-12-13 | 0/6 features |
| [v0.3.0](https://github.com/aiwithsubh/shipready/milestone/3) | Cited answers, live on the internet | 2026-12-20 | 0/6 features |
| [v0.4.0](https://github.com/aiwithsubh/shipready/milestone/4) | Evals and the ship-readiness report | 2026-12-27 | 0/6 features |
| [v0.5.0](https://github.com/aiwithsubh/shipready/milestone/6) | Guardrails and production data | 2027-01-03 | 0/0 features |
| [v1.0.0](https://github.com/aiwithsubh/shipready/milestone/5) | Launch | 2027-01-10 | 0/1 features |

## 🚧 Shipping now (v0.1.0)

- [F01 Project setup: a uv package with tests and a clean lint](https://github.com/aiwithsubh/shipready/issues/1) (#1)
- [F02 Split documents into overlapping chunks](https://github.com/aiwithsubh/shipready/issues/2) (#2)
- [F03 Load a folder of Markdown documents](https://github.com/aiwithsubh/shipready/issues/3) (#3)

## ⏭️ Next

- [F04 First real LLM call with Gemini](https://github.com/aiwithsubh/shipready/issues/4) (#4)
- [F05 JSON output, retries and Groq fallback](https://github.com/aiwithsubh/shipready/issues/5) (#5)
- [F06 Cost estimate and structured logs per LLM call](https://github.com/aiwithsubh/shipready/issues/6) (#6)
- [F07 Ingest: embed chunks and save an index](https://github.com/aiwithsubh/shipready/issues/7) (#7)
- [F08 Retrieve the top-k relevant chunks](https://github.com/aiwithsubh/shipready/issues/8) (#8)
- [F09 Your API: /health, /version and grounded answers on /ask](https://github.com/aiwithsubh/shipready/issues/9) (#9)
- [F10 Ingest straight from Notion](https://github.com/aiwithsubh/shipready/issues/10) (#10)
- [F11 Rate limit and daily cost cap](https://github.com/aiwithsubh/shipready/issues/11) (#11)
- [F12 Deploy the API to Render (public URL)](https://github.com/aiwithsubh/shipready/issues/12) (#12)
- [F13 Golden set and retrieval eval (hit@k)](https://github.com/aiwithsubh/shipready/issues/13) (#13)
- [F14 LLM-as-judge for faithfulness and relevance](https://github.com/aiwithsubh/shipready/issues/14) (#14)
- [F15 SHIP / FIX-FIRST report + one-page go-live brief](https://github.com/aiwithsubh/shipready/issues/15) (#15)
- [F16 Customer pilot demo scenario](https://github.com/aiwithsubh/shipready/issues/16) (#16)
- [F17 Prompt-injection test pack](https://github.com/aiwithsubh/shipready/issues/17) (#17)
- [F18 PII redaction before LLM calls and logs](https://github.com/aiwithsubh/shipready/issues/18) (#18)
- [F19 Trace every request](https://github.com/aiwithsubh/shipready/issues/19) (#19)
- [F20 Postgres + pgvector on Neon](https://github.com/aiwithsubh/shipready/issues/20) (#20)
- [F21 Ops dashboard (Streamlit)](https://github.com/aiwithsubh/shipready/issues/21) (#21)
- [F22 Triage agent for failed eval cases](https://github.com/aiwithsubh/shipready/issues/22) (#22)
- [F23 MCP server: ask and run_eval tools](https://github.com/aiwithsubh/shipready/issues/23) (#23)
- [F24 Deploy the dashboard + docker compose](https://github.com/aiwithsubh/shipready/issues/24) (#24)
- [F25 First fixes requested by real users](https://github.com/aiwithsubh/shipready/issues/25) (#25)

## 💡 Later (ideas, not scheduled)

- [Model-swap comparison (same eval set on two models, score diff)](https://github.com/aiwithsubh/shipready/issues/26) (#26)
- [Hybrid search (keyword BM25 + vectors) and a reranker](https://github.com/aiwithsubh/shipready/issues/27) (#27)
- [GitHub Action: run ShipReady on every pull request](https://github.com/aiwithsubh/shipready/issues/28) (#28)
- [More model providers (Claude, OpenAI, local Ollama)](https://github.com/aiwithsubh/shipready/issues/29) (#29)
- [Versioned eval datasets](https://github.com/aiwithsubh/shipready/issues/30) (#30)
- [Multi-tenant API keys and per-key usage limits](https://github.com/aiwithsubh/shipready/issues/31) (#31)
- [Slack bot front end](https://github.com/aiwithsubh/shipready/issues/32) (#32)
- [PDF and HTML document ingestion](https://github.com/aiwithsubh/shipready/issues/33) (#33)
- [Scheduled nightly eval runs with alerts](https://github.com/aiwithsubh/shipready/issues/34) (#34)
- [Incremental ingestion (skip files that haven't changed)](https://github.com/aiwithsubh/shipready/issues/35) (#35)

## ✅ Shipped

_Nothing shipped yet._
