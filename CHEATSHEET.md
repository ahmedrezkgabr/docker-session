# Docker cheat sheet

## Containers
| Command | What it does |
|---|---|
| `docker run IMAGE` | Create and start a container |
| `docker run -d -p 8080:80 --name web nginx` | Background, port mapping, a name |
| `docker run -e KEY=value IMAGE` | Set an environment variable |
| `docker run --rm IMAGE` | Delete the container when it exits |
| `docker ps` / `docker ps -a` | Running / all containers |
| `docker logs -f NAME` | Follow the logs |
| `docker exec -it NAME sh` | Open a shell inside the container |
| `docker stop NAME` / `docker start NAME` | Stop / start |
| `docker rm -f NAME` | Delete (force-stop first) |

## Images
| Command | What it does |
|---|---|
| `docker build -t name:tag .` | Build from the Dockerfile in this folder |
| `docker build -f Other.Dockerfile .` | Build from a different Dockerfile |
| `docker images` | List images |
| `docker image history IMAGE` | Show the layers |
| `docker pull IMAGE` / `docker push IMAGE` | Download / upload from a registry |
| `docker tag SRC registry/name:tag` | Give an image another name |
| `docker rmi IMAGE` | Delete an image |

## Data and networks
| Command | What it does |
|---|---|
| `-v myvol:/path` | Named volume (Docker manages it, survives the container) |
| `-v ${PWD}:/app` | Bind mount (your folder, live inside the container) |
| `docker volume ls` / `docker volume rm` | List / delete volumes |
| `docker network create NET` | Make a network |
| `--network NET` | Containers on the same network reach each other **by name** |

## Compose
| Command | What it does |
|---|---|
| `docker compose up -d` | Start everything in `compose.yaml` |
| `docker compose up -d --build` | Rebuild images first |
| `docker compose ps` | Service status |
| `docker compose logs -f SERVICE` | Follow one service's logs |
| `docker compose exec SERVICE sh` | Shell into a service |
| `docker compose watch` | Live-sync code changes |
| `docker compose down` | Stop and remove (volumes kept) |
| `docker compose down -v` | ...and delete the volumes too |

## Cleanup
| Command | What it does |
|---|---|
| `docker system df` | How much disk Docker is using |
| `docker system prune` | Remove stopped containers, unused networks, dangling images |

## Dockerfile instructions
| Instruction | Purpose |
|---|---|
| `FROM image:tag` | Base image (pin the tag!) |
| `WORKDIR /app` | Working directory |
| `COPY src dest` | Copy files into the image |
| `RUN command` | Run at **build** time (creates a layer) |
| `ENV KEY=value` | Environment variable |
| `EXPOSE 8000` | Document the port |
| `USER appuser` | Don't run as root |
| `HEALTHCHECK CMD ...` | How Docker checks the app is healthy |
| `CMD [...]` | Default command at **run** time |
| `FROM ... AS build` + `COPY --from=build` | Multi-stage build |

**Layer rule:** what changes least goes at the top, what changes most goes at the bottom. Copy `requirements.txt` / `*.csproj` → install → then copy the code.
