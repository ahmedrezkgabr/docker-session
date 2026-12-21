# Docker 101: hands-on session

A ~90 minute session that goes from "what is a container?" to running a full FastAPI + Postgres + Redis stack with one command.

## Before the session (attendees)
1. Install **Docker Desktop**: https://www.docker.com/products/docker-desktop/
2. Check that it works:
   ```powershell
   docker run hello-world
   ```
3. Pull the images ahead of time (venue Wi-Fi is slow):
   ```powershell
   docker pull nginx; docker pull postgres:17-alpine; docker pull redis:7-alpine; docker pull python:3.12-slim
   ```

## Before the session (presenter)
Also pre-build every demo so nothing is downloaded live:
```powershell
docker build -t demo-api:1.0 .\step-2-dockerfile; docker build -t demo-api:prod .\step-5-best-practices; docker compose -f .\step-4-compose\compose.yaml build; docker build -t demo-dotnet .\bonus-dotnet
```

## Agenda

| # | Part | Folder | Time |
|---|---|---|---|
| 1 | The problem: "works on my machine" | (slides) | 5 min |
| 2 | Core concepts: image, container, registry, Dockerfile | (slides) | 15 min |
| 3 | **Demo:** run other people's containers | [`step-1-run-containers`](step-1-run-containers/) | 10 min |
| 4 | **Demo:** containerize our FastAPI app | [`step-2-dockerfile`](step-2-dockerfile/) | 20 min |
| 5 | Data and networking: volumes, bind mounts, networks | [`step-3-volumes-networks`](step-3-volumes-networks/) | 10 min |
| 6 | **Demo:** Docker Compose, the whole stack | [`step-4-compose`](step-4-compose/) | 15 min |
| 7 | Production-ready images | [`step-5-best-practices`](step-5-best-practices/) | 5 min |
| + | Bonus: the same ideas in .NET | [`bonus-dotnet`](bonus-dotnet/) | (spare time) |
| 8 | What's next + Q&A | (slides) | 10 min |

Every folder has its own `README.md` with the exact commands to run.

Command reference: [CHEATSHEET.md](CHEATSHEET.md)

## Ports used
| Port | Demo |
|---|---|
| 8080 | nginx (step 1), .NET API (bonus) |
| 8000 | FastAPI (steps 2–5) |
| 5432 | Postgres (step 1) |

## If a demo breaks
- `docker ps -a` shows what's running and what exited
- `docker logs <name>` explains why it exited
- "port is already allocated" means an old container is still running: `docker rm -f <name>`
- Nuclear option (deletes all **stopped** containers, unused networks and dangling images): `docker system prune`
