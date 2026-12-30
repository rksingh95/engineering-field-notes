# Design persistent agents like distributed systems

*2026-12-24 · Distributed systems · State and recovery · Editorial archive*

A logistics agent is working on a delayed shipment when its Kubernetes Pod disappears. A replacement process alone is not enough to recover the workflow.

## Example

A durable checkpoint records the thread and progress before an external operation. A new worker resumes the application with the same thread identity; a stable operation ID prevents creating a second external side effect if the previous result is uncertain.

![Illustrative architecture: Design persistent agents like distributed systems](../../../exports/2026/12/2026-12-24-persistent-agent-recovery.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-24-persistent-agent-recovery.drawio) · [SVG vector](../../../exports/2026/12/2026-12-24-persistent-agent-recovery.svg)

## Engineering principle

- Kubernetes controllers replace disposable Pods. They do not automatically reconstruct application-level state.
- Use a durable LangGraph checkpointer for thread state and a suitable store for long-lived cross-thread memory. Resume behavior depends on the application's configuration and execution semantics.
- Isolate side effects in tasks, persist stable operation IDs, and use an idempotent service contract. Add bounded retries and explicit approval interrupts for long-running work.

## Validate it

Terminate a worker before and after a side effect, resume from an external checkpoint, and reconcile ambiguous results. Verify approval and retry limits remain intact.

## Key takeaway

**Make state durable, execution replaceable, and side effects idempotent.**

## Further reading

- [Kubernetes — Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/)
- [LangGraph — persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [LangGraph — Functional API](https://docs.langchain.com/oss/python/langgraph/functional-api)

*This example is illustrative; the article does not claim that a real production system was tested.*
