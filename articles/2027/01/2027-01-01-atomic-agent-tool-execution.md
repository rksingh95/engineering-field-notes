# Valid AI tool calls can still race

*2027-01-01 · AI engineering · Transactional invariants · Editorial date*

An AI agent can send a perfectly valid tool request and still break a business invariant. The missing check may be concurrency, not intelligence.

## A concrete example

Imagine two authorized agents each asking an inventory service to reserve four units of a SKU with five available. Both requests pass schema validation. If each worker reads five and then writes a reservation independently, the system can oversell.

## The architecture

![UML sequence example: concurrent conditional stock updates; one commits, the other updates zero rows.](../../../exports/2027/01/2027-01-01-atomic-agent-tool-execution.png)

[Editable draw.io source](../../../diagrams/2027/01/2027-01-01-atomic-agent-tool-execution.drawio) · [SVG vector](../../../exports/2027/01/2027-01-01-atomic-agent-tool-execution.svg)

## Practical implementation

MCP defines tool schemas and requires servers to validate inputs. Authorization and schema checks are necessary, but neither establishes that a changing business condition still holds at execution time.

For this illustrative single-row invariant, validate a positive quantity and authorize the SKU before issuing a parameterized update inside the inventory service:

```sql
UPDATE inventory
SET available = available - :qty
WHERE sku = :sku AND available >= :qty
RETURNING available;
```

Assume a unique SKU row, nonnegative initial stock, and that every reservation uses the same guarded write. In PostgreSQL's Read Committed isolation, a concurrent updater waits for the earlier write and re-evaluates its condition after that transaction commits. One request reserves four units; the other changes zero rows. Report success only after commit; a zero-row result is a business rejection (or an unknown SKU).

For a real reservation, persist the reservation record and idempotency key in the same transaction. Hot rows can create contention. Multi-row invariants may need stronger isolation or explicit locking, with appropriate retry handling.

## How to validate it

Start with five units. Run two independent transactions reserving four each, deliberately holding the first lock until the second attempts its update. Assert exactly one committed reservation and one remaining unit. Test zero and negative quantities, duplicate requests, and rollback. This is a recommended integration test, not a reported production result.

## Key takeaway

**Validate changing business conditions atomically with the write, not just before it.**

## Further reading

- [MCP tools specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [PostgreSQL 18 — transaction isolation (2025 release series)](https://www.postgresql.org/docs/18/transaction-iso.html)
- [PostgreSQL 18 — UPDATE and RETURNING](https://www.postgresql.org/docs/18/sql-update.html)
