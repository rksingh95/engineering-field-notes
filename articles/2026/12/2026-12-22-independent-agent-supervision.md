# An agent should not enforce its own safety boundaries

*2026-12-22 · Agent security · Trust boundary · Editorial archive*

A coding agent's prompt says not to modify production. But a prompt is not a permission boundary.

## Example

A coding agent proposes either running tests in a sandbox or modifying production infrastructure. An external policy enforcement point evaluates the action and denies the production request.

![Illustrative architecture: An agent should not enforce its own safety boundaries](../../../exports/2026/12/2026-12-22-independent-agent-supervision.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-22-independent-agent-supervision.drawio) · [SVG vector](../../../exports/2026/12/2026-12-22-independent-agent-supervision.svg)

## Engineering principle

- Treat proposed tool arguments as untrusted input. Validate identity, scope, permitted actions and applicable execution budgets outside the LLM.
- Apply least privilege to tokens, tools, network access and execution environments. The protected service must enforce authorization or reject bypass routes.
- Use independent approval for high-impact actions and record both decisions and actual outcomes. If a required control is unavailable, fail closed for that action.

## Validate it

Send valid test requests and forbidden production requests, malformed tool arguments and bypass attempts. Assert that denied requests produce no protected side effect.

## Key takeaway

**Let the agent propose; independent policy determines what executes.**

## Further reading

- [OWASP GenAI Security — tool misuse and exploitation](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/)
- [Kubernetes ServiceAccounts](https://kubernetes.io/docs/concepts/security/service-accounts/)

*This example is illustrative; the article does not claim that a real production system was tested.*
