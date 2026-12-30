# Not every AI decision needs a reasoning model

*2026-12-18 · Orchestration · Activity diagram · Editorial archive*

Why invoke a powerful generative model when a well-defined business rule could answer a routine request? Use reasoning where it adds value.

## Example

A customer asks about order status, disputes a claim, or sends an ambiguous request. A routing component chooses a deterministic workflow, a reasoning model, or a human review path.

![Illustrative architecture: Not every AI decision needs a reasoning model](../../../exports/2026/12/2026-12-18-selective-reasoning.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-18-selective-reasoning.drawio) · [SVG vector](../../../exports/2026/12/2026-12-18-selective-reasoning.svg)

## Engineering principle

- Use explicit rules for known routine intents where rules can reliably decide the path.
- Use a suitable model for ambiguous or complex reasoning; evaluate a classifier or specialized router separately when one is useful.
- Route uncertainty to a safe fallback. Confidence thresholds are not universal and should be calibrated on representative examples.

## Validate it

Compare routing errors, task correctness, latency and cost against a baseline. Evaluate high-risk misroutes independently. Do not equate lower inference cost with better overall results.

## Key takeaway

**Reason when necessary; execute deterministically when appropriate.**

## Further reading

- [LangGraph overview — deterministic and agentic steps](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangSmith — manage evaluation datasets](https://docs.langchain.com/langsmith/manage-datasets)

*This example is illustrative; the article does not claim that a real production system was tested.*
