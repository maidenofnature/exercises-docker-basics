# Docker course HTTP service

A small HTTP service for DevOps with Docker exercise 1.15. It runs as a non-root user and has no third-party Python dependencies.

## Run locally

From the repository root, build and run the image.

```sh
docker build -t docker-course-api:local 1_15
docker run --rm -p 127.0.0.1:8080:8080 docker-course-api:local
```

Open [the service](http://127.0.0.1:8080/) or check its health in another terminal.

```sh
curl -fsS http://127.0.0.1:8080/health
```

The expected response is `{"status": "ok"}`. The root endpoint returns the service name and version. Unknown paths return a JSON error with HTTP status 404.

## Tests

Run `python3 -m unittest discover -s 1_15 -v` from the repository root. The image includes a health check and listens on port 8080.
