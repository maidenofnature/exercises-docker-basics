# Docker course HTTP API
[Open the deployed API](https://exercises-docker-basics-production.up.railway.app/) · [Check its health](https://exercises-docker-basics-production.up.railway.app/health)
## Deployment on Railway
The service uses the GitHub repository `maidenofnature/exercises-docker-basics` and the `main` branch. Railway builds the [Dockerfile](1_15/Dockerfile) with `/1_15` as the root directory. The Python process runs as UID 10001 and listens on port 8080. Railway routes the public HTTPS domain to that port and checks `GET /health` before switching traffic.
The target for automatic deployments is the production environment. The GitHub integration needs access to this repository to deliver new commits to Railway. The [service configuration](.railway/railway.ts) records the build settings. The [cloud exercise answer](1_16/answer) describes the deployment.
## Run locally
Run these commands from the repository root.
```sh
docker build -t docker-course-api:local 1_15
docker run --rm -p 127.0.0.1:8080:8080 docker-course-api:local
```
In another terminal, check both endpoints.
```sh
curl -fsS http://127.0.0.1:8080/
curl -fsS http://127.0.0.1:8080/health
```
The first endpoint returns the service name and version. The health endpoint returns `{"status": "ok"}`.
