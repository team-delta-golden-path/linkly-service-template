# linkly-service-template

Starting point for every new Linkly service: Dockerfile, shared pipeline and Helm values, so a service goes live in 30 minutes.

New services are created from this template automatically by the platform's front door. Do not copy it by hand.

What will live here (being built):

| Part | Purpose |
| --- | --- |
| `Dockerfile` | Standard, small container image |
| `.github/workflows/` | Calls the shared pipeline: build once, scan, SBOM, sign, push to ECR |
| `chart-values.yaml` | Values for the shared Helm chart: HTTPS route, health checks, dashboard |

Branching: `main` only, changes by pull request with one approval. See ADR-0003 in `linkly-golden-path`.
