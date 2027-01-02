# Engineering Field Notes

A daily technical journal on reliable AI agents, software architecture, distributed systems, Python, cloud infrastructure and practical engineering leadership.

**A short engineering article every day, and a runnable failure lab every Tuesday:** [subscribe on Substack](https://engfieldnotes.substack.com)

New daily editions pair a concise daily-interest briefing with a deeper, source-backed engineering article. The historical archive contains standalone articles. The diagrams are designed for technical clarity, and their native draw.io files remain editable.

## Latest article

**[Your AI agent's telemetry is also a security boundary](articles/2027/01/2027-01-02-privacy-preserving-agent-telemetry.md)** — 2 January 2027  
Why AI observability needs a privacy-preserving data-release boundary.

![Illustrative privacy-preserving agent telemetry data flow](exports/2027/01/2027-01-02-privacy-preserving-agent-telemetry.svg)

[Full article](articles/2027/01/2027-01-02-privacy-preserving-agent-telemetry.md) · [Editable draw.io source](diagrams/2027/01/2027-01-02-privacy-preserving-agent-telemetry.drawio) · [Briefing notes](briefings/2027/01/2027-01-02.md)

## Article archive

Historical entries use the date of the prepared or intended social post, not an independently verified publication timestamp. The archive begins with the dated topics recoverable from the editorial conversation.

| Date | Article | Topic | Diagram |
|---|---|---|---|
| 2027-01-02 | [Your AI agent's telemetry is also a security boundary](articles/2027/01/2027-01-02-privacy-preserving-agent-telemetry.md) | Agent observability and privacy | [Draw.io](diagrams/2027/01/2027-01-02-privacy-preserving-agent-telemetry.drawio) · [SVG](exports/2027/01/2027-01-02-privacy-preserving-agent-telemetry.svg) |
| 2027-01-01 | [Valid AI tool calls can still race](articles/2027/01/2027-01-01-atomic-agent-tool-execution.md) | Transactional invariants | [Draw.io](diagrams/2027/01/2027-01-01-atomic-agent-tool-execution.drawio) · [SVG](exports/2027/01/2027-01-01-atomic-agent-tool-execution.svg) |
| 2026-12-31 | [Autonomy is not authority: giving AI agents their own identities](articles/2026/12/2026-12-31-agent-identity.md) | Agent security | [Draw.io](diagrams/2026/12/2026-12-31-agent-identity.drawio) · [SVG](exports/2026/12/2026-12-31-agent-identity.svg) |
| 2026-12-30 | [Task completed. Engineering still failed.](articles/2026/12/2026-12-30-engineering-quality-gates.md) | Software architecture | [Draw.io](diagrams/2026/12/2026-12-30-engineering-quality-gates.drawio) · [SVG](exports/2026/12/2026-12-30-engineering-quality-gates.svg) |
| 2026-12-29 | [Generating code is not proving correctness](articles/2026/12/2026-12-29-verification-before-deployment.md) | Software factory | [Draw.io](diagrams/2026/12/2026-12-29-verification-before-deployment.drawio) · [SVG](exports/2026/12/2026-12-29-verification-before-deployment.svg) |
| 2026-12-28 | [Benchmark the agent system, not just the model](articles/2026/12/2026-12-28-benchmark-the-agent-harness.md) | Agent evaluation | [Draw.io](diagrams/2026/12/2026-12-28-benchmark-the-agent-harness.drawio) · [SVG](exports/2026/12/2026-12-28-benchmark-the-agent-harness.svg) |
| 2026-12-27 | [Discovery is not authorization](articles/2026/12/2026-12-27-discovery-is-not-authorization.md) | MCP/A2A | [Draw.io](diagrams/2026/12/2026-12-27-discovery-is-not-authorization.drawio) · [SVG](exports/2026/12/2026-12-27-discovery-is-not-authorization.svg) |
| 2026-12-26 | [Your agent passed the task. Did it pass the policy?](articles/2026/12/2026-12-26-agent-evaluation-policy.md) | Agent evaluation | [Draw.io](diagrams/2026/12/2026-12-26-agent-evaluation-policy.drawio) · [SVG](exports/2026/12/2026-12-26-agent-evaluation-policy.svg) |
| 2026-12-24 | [Design persistent agents like distributed systems](articles/2026/12/2026-12-24-persistent-agent-recovery.md) | Distributed systems | [Draw.io](diagrams/2026/12/2026-12-24-persistent-agent-recovery.drawio) · [SVG](exports/2026/12/2026-12-24-persistent-agent-recovery.svg) |
| 2026-12-23 | [Do not load every tool into an agent's context](articles/2026/12/2026-12-23-deferred-tool-discovery.md) | MCP | [Draw.io](diagrams/2026/12/2026-12-23-deferred-tool-discovery.drawio) · [SVG](exports/2026/12/2026-12-23-deferred-tool-discovery.svg) |
| 2026-12-22 | [An agent should not enforce its own safety boundaries](articles/2026/12/2026-12-22-independent-agent-supervision.md) | Agent security | [Draw.io](diagrams/2026/12/2026-12-22-independent-agent-supervision.drawio) · [SVG](exports/2026/12/2026-12-22-independent-agent-supervision.svg) |
| 2026-12-18 | [Not every AI decision needs a reasoning model](articles/2026/12/2026-12-18-selective-reasoning.md) | Orchestration | [Draw.io](diagrams/2026/12/2026-12-18-selective-reasoning.drawio) · [SVG](exports/2026/12/2026-12-18-selective-reasoning.svg) |
| 2026-12-17 | [MCP and A2A solve different problems](articles/2026/12/2026-12-17-mcp-vs-a2a.md) | Interoperability | [Draw.io](diagrams/2026/12/2026-12-17-mcp-vs-a2a.drawio) · [SVG](exports/2026/12/2026-12-17-mcp-vs-a2a.svg) |
| 2026-12-16 | [Your AI agent needs safe retries](articles/2026/12/2026-12-16-safe-agent-retries.md) | Distributed systems | [Draw.io](diagrams/2026/12/2026-12-16-safe-agent-retries.drawio) · [SVG](exports/2026/12/2026-12-16-safe-agent-retries.svg) |

## Repository guide

- `briefings/` — dated daily news and engineering insight notes.
- `articles/` — standalone, article-length Markdown explainers.
- `diagrams/` — native editable draw.io documents.
- `exports/` — rendered SVG or PNG graphics for articles and social posts.
- `social/` — LinkedIn, Threads and X drafts; not publication records.
- `substack/` — the final version of each article as published on Substack, with its diagram and social posts.
- `templates/` — article and editorial guidance.
- `scripts/` — deterministic diagram generators and structural validation.

Runnable code for the articles lives in [field-notes-code](https://github.com/rksingh95/field-notes-code).

Read the [editorial and diagram standards](templates/EDITORIAL.md) for the workflow, and the [article template](templates/ARTICLE.md) for the expected structure.

## Quality commitments

Documented behavior is distinguished from illustrative designs and engineering recommendations. Performance claims require direct evidence. Links and diagrams are checked before an edition is published; no credentials, private employer information or personal details belong in this repository.
