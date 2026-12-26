# linkly-service-template

Starting point for every new Linkly service: Dockerfile and shared pipeline, so a service goes live in 30 minutes.

New services are created from this template automatically by the platform's front door. Do not copy it by hand.

What is here:

| Part | Purpose |
| --- | --- |
| `Dockerfile` | Small starter image (Alpine with httpd) that serves `app/` on port 8080 |
| `app/` | Placeholder app with `/healthz` |
| `templates/` | Starter apps for go and python, chosen on the request form |
| `.github/workflows/build.yml` | Calls the shared pipeline: build once, scan, SBOM, sign, push to ECR |

The HTTPS route, health checks and dashboard come from the shared Helm chart in `linkly-gitops`, so there are no chart values in this repo.

Branching: `main` only, changes by pull request with one approval. See ADR-0003 in `linkly-golden-path`.


## Dockerfile templates

Copy the folder for your language into the root of your repo, then change the last line (`CMD` or `ENTRYPOINT`) to your app's start command. Your app must listen on port 8080 and respond on `/healthz`.

| Template | Final image | Runs as |
|----------|-------------|---------|
| python | python:3.15-alpine | 10001 |
| go | distroless static (no shell) | 65532 |

| Rule | Why |
|------|-----|
| Base image pinned by digest, Dependabot bumps it weekly | Same build every time, and patches still arrive through a reviewed PR |
| Multi-stage build | Build tools stay in the first stage, final image is small |
| Dependency file copied before the code | Docker reuses the install layer when only code changes |
| `.dockerignore` | Keeps `.git`, `.env` and keys out of the image |
| Numeric non-root `USER` | Required by the chart's `runAsNonRoot` |
| `--no-cache-dir` | No pip cache left in the image |
| `CMD` in `["exec", "form"]` | App gets stop signals, so pods shut down cleanly |
| Logs to stdout (`PYTHONUNBUFFERED`) | `kubectl logs` and CloudWatch can see them |
| No `HEALTHCHECK` | Kubernetes ignores it. The chart's probes hit `/healthz` instead |
| No secrets, no `ADD` | Secrets come from the cluster at runtime. `COPY` is predictable |
