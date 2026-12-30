# Generating code is not proving correctness

*2026-12-29 · Software factory · Verification pipeline · Editorial archive*

A payment implementation compiles and its tests pass. It can still charge a customer twice if a critical concurrency or retry case was not covered.

## Example

An illustrative release candidate passes existing unit tests but fails an independent duplicate-payment invariant check. Deployment is blocked until remediation and re-verification.

![Illustrative architecture: Generating code is not proving correctness](../../../exports/2026/12/2026-12-29-verification-before-deployment.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-29-verification-before-deployment.drawio) · [SVG vector](../../../exports/2026/12/2026-12-29-verification-before-deployment.svg)

## Engineering principle

- Acceptance criteria, tests, static analysis, and risk-based verification address different classes of failure.
- Formal methods can establish precisely specified properties under the assumptions of a mathematical model. A proof does not automatically establish correctness beyond its model and assumptions.
- Use an independent release authorization gate after required checks. A failed gate must block the candidate rather than be overridden by the coding agent.

## Validate it

Specify the invariant and its assumptions; test a counterexample with duplicate delivery, retry or concurrency. A formal proof, if used, must actually cover the specified implementation model.

## Key takeaway

**Code generation proposes; independent verification builds trust.**

## Further reading

- [Lean — Theorem Proving in Lean 4, introduction](https://lean-lang.org/theorem_proving_in_lean4/Introduction/)
- [GitHub — deployment environments and protection rules](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)

*This example is illustrative; the article does not claim that a real production system was tested.*
