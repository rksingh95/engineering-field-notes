# Do not load every tool into an agent's context

*2026-12-23 · MCP · Capability discovery · Editorial archive*

A customer asks where their order is. Why include the schemas of every payment, inventory and support tool in the model's immediate context?

## Example

An MCP-enabled host searches its permitted tool catalog, selects the shipment-status tool for the task, and exposes only the relevant schema to the model. Other permitted tools are not loaded into this turn.

![Illustrative architecture: Do not load every tool into an agent's context](../../../exports/2026/12/2026-12-23-deferred-tool-discovery.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-23-deferred-tool-discovery.drawio) · [SVG vector](../../../exports/2026/12/2026-12-23-deferred-tool-discovery.svg)

## Engineering principle

- MCP servers advertise tool definitions through the tools capability. A host may select the relevant subset for model context; deferred selection is an application/harness pattern, not a mandatory protocol feature.
- Distinguish relevance filtering from credential scope. In the applicable MCP specification, tools listed may depend on the authorization presented by the request.
- Validate permissions again at actual invocation. Selective exposure may save context, but its effect on correctness and latency should be measured.

## Validate it

Run identical tasks with full and selective exposure. Track token usage, tool-choice accuracy, missed tools, and execution outcomes; test that unauthorized calls are denied.

## Key takeaway

**Expose the right capabilities at the right moment.**

## Further reading

- [MCP specification — tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [LangGraph overview — agent harness context](https://docs.langchain.com/oss/python/langgraph/overview)

*This example is illustrative; the article does not claim that a real production system was tested.*
