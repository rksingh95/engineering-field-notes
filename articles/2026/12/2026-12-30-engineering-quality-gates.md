# Task completed. Engineering still failed.

*2026-12-30 · Software architecture · Quality gates · Editorial archive*

An AI-generated feature can satisfy functional tests while violating domain boundaries and making future changes harder.

## Example

An implementation passes acceptance tests but adds an unauthorized dependency from the domain layer to infrastructure. The architectural gate identifies the boundary violation, so the release is withheld.

![Illustrative architecture: Task completed. Engineering still failed.](../../../exports/2026/12/2026-12-30-engineering-quality-gates.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-30-engineering-quality-gates.drawio) · [SVG vector](../../../exports/2026/12/2026-12-30-engineering-quality-gates.svg)

## Engineering principle

- Functional correctness and engineering quality are distinct evaluation targets.
- Express project-specific architectural rules as checkable constraints where possible. Maintainability, security and operational reliability need evidence appropriate to each system.
- Treat required gates as independent. A passing functional score must not cancel a blocking architecture or security failure. This is a proposed quality framework, not an official industry scoring standard.

## Validate it

Add an architecture test with a known forbidden dependency, then verify the pipeline blocks it. Review maintainability tradeoffs and security evidence separately.

## Key takeaway

**Measure engineering outcomes, not only task completion.**

## Further reading

- [Martin Fowler — Governing data products using fitness functions](https://martinfowler.com/articles/fitness-functions-data-products.html)
- [Martin Fowler — Technical debt as a scale-up bottleneck](https://martinfowler.com/articles/bottlenecks-of-scaleups/01-tech-debt.html)
- [GitHub — deployment protection rules](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)

*This example is illustrative; the article does not claim that a real production system was tested.*
