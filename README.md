<p align="center">
  <img src="assets/banner.png" alt="Linkly Service Template" width="100%">
</p>

This repository supplies the Go and Python starter apps and the build workflow for new Linkly services. Both starters include a health check so Kubernetes can tell when the app is ready.

## How it works

```mermaid
flowchart LR
    go["Go starter"] --> repo["Your new<br/>repository"]
    python["Python starter"] --> repo
    workflow["Shared build<br/>workflow"] --> repo
    repo -- "Pull request" --> scan["Build and scan"]
    repo -- "Push to main" --> publish["Build, scan,<br/>publish and sign"]

    classDef path fill:#FFCE2E,stroke:#0A5C43,stroke-width:2px,color:#10261E
    classDef done fill:#0A5C43,stroke:#FFCE2E,stroke-width:2px,color:#FFFFFF
    class go,python,workflow,repo,scan path
    class publish done
```

1. Choose a starter on the **New service** form. After approval and merge, the platform copies the selected folder into the root of your new repository and adds the shared build workflow.
2. Each pull request to `main` builds an image and scans its software packages. A push to `main` repeats the checks, publishes the image to Amazon’s container registry and signs it.

## What's inside

| Path | What it does |
| --- | --- |
| `templates/go/` | Starts a Go web server from `main.go`. |
| `templates/python/` | Starts a Python web server from `app/main.py`. |
| `Dockerfile` and `app/` | Build this repository’s own image, which serves a static health check. |
| `.github/workflows/build.yml` | Calls the shared Linkly build workflow. |

## How to use it

1. In `linkly-golden-path`, open **Issues → New issue → New service**. Choose **New Go service** or **New Python service**.
2. Follow the request for updates. In the new repository, edit `main.go` or `app/main.py` and open a pull request against `main`.
3. Keep the app listening on port `8080`. Check that a request to `/healthz` returns HTTP 200 when the app is healthy.

## Good to know

- Already have code? Choose **My own code** and supply the repository and full 40-character commit ID. The platform replaces the imported `.github/` with Linkly’s configuration. Include a root `Dockerfile`.
- The shared chart supplies routing, health checks and a dashboard. Keep deployment settings in `linkly-gitops`.
- Changes to this template need one approval. Edit the language folder to change what new services receive.

## Learn more

- [Starter images and build checks](docs/starter-images.md)
- [Shared service chart](https://github.com/team-delta-golden-path/linkly-gitops/tree/main/gitops/charts/service)
- [Why Linkly protects main](https://github.com/team-delta-golden-path/linkly-golden-path/blob/main/docs/adrs/0003-use-trunk-based-development-with-protected-main.md)
