# Your AI agent needs safe retries

*2026-12-16 · Distributed systems · Idempotency · Editorial archive*

A refund succeeds, but the response is lost. The agent retries. Without a deduplication contract, the customer could receive the refund twice.

## Example

Consider an illustrative €49 refund. An unsafe retry can create a second refund; a correctly designed idempotent API recognizes the same logical operation and returns its recorded outcome rather than performing it again.

![Illustrative architecture: Your AI agent needs safe retries](../../../exports/2026/12/2026-12-16-safe-agent-retries.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-16-safe-agent-retries.drawio) · [SVG vector](../../../exports/2026/12/2026-12-16-safe-agent-retries.svg)

## Engineering principle

- Assign a stable operation ID before the first attempt and persist it across retries.
- At the service boundary, atomically associate the operation ID with the intended side effect or use a downstream provider's idempotency contract. Reject conflicting intent under the same key.
- Use bounded retries and reconciliation when the previous outcome is uncertain; a timeout alone is not evidence that an operation failed.

## Validate it

Simulate a lost response after success, concurrent retries with the same key, and a conflicting request. Verify one intended side effect within the supported deduplication window.

## Key takeaway

**Retry the request, not the side effect.**

## Further reading

- [AWS Builders' Library — Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)
- [LangGraph Functional API — side effects and tasks](https://docs.langchain.com/oss/python/langgraph/functional-api)

*This example is illustrative; the article does not claim that a real production system was tested.*
