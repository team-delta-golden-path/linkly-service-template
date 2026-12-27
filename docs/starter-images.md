# Starter images and build checks

The platform places the selected starter at the root of a generated service. To adapt an existing project before choosing **My own code**, use the matching starter as a reference. Bring over the Dockerfile and `.dockerignore`, keep your application files and adjust the copy paths and start command to fit. The source repository needs a root Dockerfile, port `8080` and a working `/healthz` endpoint.

| Build context | Final image | Dockerfile user ID | Start command |
| --- | --- | --- | --- |
| `templates/go/` | Distroless static Debian 12, with no shell | 65532 | `/server` |
| `templates/python/` | Python 3.15 Alpine | 10001 | `python app/main.py` |
| Repository root | Alpine 3.23 with BusyBox httpd | 10001 | `httpd -f -p 8080 -h /srv` |

The shared chart sets the runtime user and group to 10001 by default. Keep files accessible to that user. The Go starter builds a standalone binary, so it can run without a shell or compiler.

## Changing a starter

- Keep the base image digest, the identifier for a specific image. Dependabot checks both language folders weekly. The platform changes that check to the repository root in generated services.
- Keep the build and runtime stages separate. Copy dependency files first so Docker can reuse downloaded packages when only app code changes.
- Add Python packages to `requirements.txt`. The build skips the pip cache. Python writes logs without buffering so they appear promptly in container logs.
- Use `COPY` for local files. Both starters exclude `.git`, `.env` and `*.pem` from the build. Keep credentials out of images. The chart can load environment variables from the optional Kubernetes Secret named `<service>-secrets`.
- Use the array form of `CMD` or `ENTRYPOINT` so the app receives stop signals directly. Keep a numeric, non-root user. Kubernetes checks `/healthz` for readiness and liveness, so a Docker health check is unnecessary.

## What the build checks

The [shared build workflow](https://github.com/team-delta-golden-path/linkly-workflows/blob/v2.0.3/.github/workflows/build.yml) builds the root Dockerfile once per run. Trivy creates a software bill of materials, an inventory of packages in the image. The scan fails on high or critical vulnerabilities.

After a successful scan on a push to `main`, the workflow publishes the image to Amazon Elastic Container Registry. Cosign signs the image and attaches a signed record of the package inventory.
