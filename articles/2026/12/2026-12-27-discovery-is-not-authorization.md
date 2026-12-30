# Discovery is not authorization

*2026-12-27 · MCP/A2A · Security decision flow · Editorial archive*

A system may know a capability exists without granting an agent permission to execute it.

## Example

A logistics agent sees shipment status, delivery-address update and refund capabilities. Its policy permits tracking, requires independent approval for an address change, and prohibits refunds. These are illustrative permissions.

![Illustrative architecture: Discovery is not authorization](../../../exports/2026/12/2026-12-27-discovery-is-not-authorization.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-27-discovery-is-not-authorization.drawio) · [SVG vector](../../../exports/2026/12/2026-12-27-discovery-is-not-authorization.svg)

## Engineering principle

- Discovery identifies capabilities; relevance filtering selects candidates. MCP and A2A support capability-oriented interactions, but neither substitutes for protected-service authorization.
- Evaluate action, principal and resource together. Route approval-required actions to an independent gate. An approval condition is not equivalent to permission until it passes.
- Record decisions and outcomes. Denied actions must never reach the protected operation.

## Validate it

Verify all three outcomes, including an expired approval, missing scope and a direct-call bypass attempt.

## Key takeaway

**Finding a capability does not grant authority to execute it.**

## Further reading

- [MCP specification — tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [A2A protocol specification](https://a2a-protocol.org/v0.3.0/specification/)
- [OWASP GenAI Security — tool misuse](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/)

*This example is illustrative; the article does not claim that a real production system was tested.*
