# Your agent passed the task. Did it pass the policy?

*2026-12-26 · Agent evaluation · Decision criteria · Editorial archive*

Resolving a shipment exception is not a success if the agent accessed unauthorized customer data along the way.

## Example

A hypothetical task has the desired outcome, but the recorded trajectory includes an unauthorized action. A task-only evaluator passes it; an evaluation with a hard policy gate fails it.

![Illustrative architecture: Your agent passed the task. Did it pass the policy?](../../../exports/2026/12/2026-12-26-agent-evaluation-policy.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-26-agent-evaluation-policy.drawio) · [SVG vector](../../../exports/2026/12/2026-12-26-agent-evaluation-policy.svg)

## Engineering principle

- Evaluate the requested result, permission compliance, execution integrity, reporting accuracy, and failure handling separately.
- Use task-specific deterministic assertions for critical constraints. Trajectory evaluation can check tool calls and actions in addition to the final response.
- Treat critical policy violations as blocking failures, even if the task result is correct. The five dimensions are a proposed rubric, not an industry benchmark.

## Validate it

Construct positive and negative traces, including misleading success responses and unsafe side effects. Evaluate policy evidence rather than relying only on an LLM judge.

## Key takeaway

**Evaluate what was achieved and how it was achieved.**

## Further reading

- [LangChain — Agent Evals and trajectory evaluation](https://docs.langchain.com/oss/python/langchain/test/evals)
- [OWASP GenAI Security — tool misuse and exploitation](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/)

*This example is illustrative; the article does not claim that a real production system was tested.*
