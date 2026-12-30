# Autonomy is not authority: giving AI agents their own identities

*2026-12-31 · Agent security · Workload identity · Editorial archive*

An autonomous coding agent can propose changes, run tests and reason about production. None of that means it should have permission to deploy.

## Separate identity from authority

Imagine three workloads: a coding agent creates pull requests, a review agent records findings, and a deployment agent requests an approved release. Give each a distinct identity and only the permissions its role requires.

![Four independent authorization requests: coding and review PR actions are allowed, an approved deployment is allowed, and a coding agent's deployment request is denied.](../../../exports/2026/12/2026-12-31-agent-identity.svg)

[Editable draw.io diagram](../../../diagrams/2026/12/2026-12-31-agent-identity.drawio) · [SVG vector](../../../exports/2026/12/2026-12-31-agent-identity.svg)

## Engineering principle

- **Authenticate:** identify each workload using appropriate, preferably short-lived credentials.
- **Authorize:** check the requested action, resource and relevant policy independently of the model.
- **Approve:** for production deployments, verify independent approval bound to the intended release and target. Missing approval means no deployment.
- **Enforce and audit:** the protected service must enforce authorization or reject bypass routes. Record decisions and execution outcomes without storing secrets.

A valid identity does not grant every permission. Tool discovery does not grant authority either.

## Practical implementation

Kubernetes ServiceAccounts establish workload identities; scoped RBAC controls Kubernetes API access. GKE Workload Identity Federation supports fine-grained IAM permissions to supported Google Cloud APIs without distributing static service account keys. OAuth client credentials can authenticate confidential clients for pre-arranged access where supported.

Deployment systems such as GitHub Actions environments support protection rules and required reviewers, subject to configuration and plan availability. These are complementary mechanisms, not a single turnkey stack.

## Validate it

Test unauthorized deployment, missing or mismatched approval, expired credentials and unavailable policy services. Assert that denied requests produce no protected side effect, and that decisions are traceable.

## Key takeaway

**Give every autonomous agent its own identity, scoped permissions and audit trail.**

## Further reading

- [Kubernetes — ServiceAccounts](https://kubernetes.io/docs/concepts/security/service-accounts/)
- [Google Cloud — Workload Identity Federation for GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/workload-identity)
- [IETF — OAuth 2.0 client credentials grant](https://datatracker.ietf.org/doc/html/rfc6749#section-4.4)
- [GitHub — deployments and environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)

*Illustrative architecture and recommended controls; not a claim of a production deployment or tested live system.*
