# DevOps Take-Home Service

A small FastAPI HTTP service packaged with Docker and Docker Compose. It exposes a health endpoint and one application endpoint, and it runs locally without cloud services.

## Requirements

- Docker Desktop (or Docker Engine) with the Compose plugin
- Python 3.12 or newer only if you want to run the tests on your machine

## Start the service

From this directory, run:

```sh
docker compose up --build
```

Compose builds the image and starts the service on port `8000`. To run it in the background instead, use `docker compose up --build -d`.

## Verify the endpoints and health

In another terminal, request both endpoints:

```sh
curl http://localhost:8000/
curl http://localhost:8000/health
```

Expected responses:

```json
{"message":"DevOps take-home service is running"}
{"status":"ok"}
```

Check the container's health state:

```sh
docker compose ps
```

The `app` service should show `healthy` after its first successful health check. Compose calls `/health` every 10 seconds, allows 3 seconds per check, and marks the container unhealthy after 3 consecutive failures.

## Run the automated tests

The tests can run on the host with Python 3.12 or newer:

```sh
python -m venv .venv
```

Activate the environment, then install the pinned dependencies and run the tests:

```sh
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux (use this activation command instead on those systems)
# source .venv/bin/activate

python -m pip install -r requirements.txt
python -m pytest
```

There are two tests: one for `/health` and one for `/`.

## Logs and troubleshooting

View recent logs or follow them live:

```sh
docker compose logs app
docker compose logs -f app
```

If the service does not start or respond:

1. Check `docker compose ps` and `docker compose logs app` for the container state and startup errors.
2. Confirm port `8000` is not already in use. If it is, change the host side of the port mapping in `compose.yaml` (for example, `8001:8000`) and request `http://localhost:8001`.
3. Rebuild after changing dependencies or the Dockerfile with `docker compose up --build`.
4. Stop the service with `docker compose down`, then start it again.

## Health checks and crash recovery

The Compose health check reports whether the service responds successfully at `/health`. A health check marks a container healthy or unhealthy; it does not restart an unhealthy container by itself.

The `unless-stopped` restart policy asks Docker to restart the container if its main process exits unexpectedly. To see the policy recover from a process crash, start the service in the background and terminate the application process inside the container:

```sh
docker compose up --build -d
docker compose exec app python -c "import os, signal; os.kill(1, signal.SIGTERM)"
docker compose ps
```

Docker should restart the container after its main process exits. Allow a few seconds for it to start and become healthy. A deliberate `docker compose stop` stops it without automatic restart; `docker compose down` removes the Compose container.

To stop a foreground `docker compose up`, press `Ctrl+C`. For a background service, run `docker compose down`.

## AI coding assistant usage

I used OpenAI Codex to plan and implement the service. I first reviewed its proposed approach, then asked it to create the FastAPI application, Dockerfile, Docker Compose configuration, tests, and README.

I reviewed the generated files, understood the configuration, built and ran the container, tested both endpoints, verified automatic container recovery, and ran the automated tests.

## What I would improve with more time

- Add integration tests for the containerized application.
- Add structured logging and application metrics.
- Configure CI/CD to automatically build and test the Docker image.
- Add deployment automation and monitoring.