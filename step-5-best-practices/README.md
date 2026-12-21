# Step 5: Production-ready images

The same app as Step 2, with a better Dockerfile:

| Practice | Why it matters |
|---|---|
| **Multi-stage build** | Build tools stay out of the final image, so it's smaller and has less to attack |
| **Slim base image, pinned tag** (`python:3.12-slim`) | Smaller, and the build gives the same result tomorrow. Never rely on `latest` |
| **Non-root user** (`USER appuser`) | If the app is compromised, the attacker isn't root |
| **HEALTHCHECK** | Docker (and orchestrators) know when the app is actually working |
| **`.dockerignore`** | No `.env`, `.git` or caches leaking into the image |
| **No secrets in the image** | Pass them at runtime: `-e`, `--env-file`, or secrets |

## Try it
```powershell
cd step-5-best-practices
```
```powershell
docker build -t demo-api:prod .
```
```powershell
docker run -d -p 8000:8000 --name api-prod demo-api:prod
```
```powershell
docker ps
```
After about 10 seconds the STATUS column shows **(healthy)**.

Confirm it isn't running as root:
```powershell
docker exec api-prod whoami
```

Compare image sizes:
```powershell
docker images demo-api
```
> Be honest with the audience: for **this** tiny app, `prod` is about the same size as `1.0` (~250 MB), because nothing gets compiled. Multi-stage pays off when the build needs heavy tools: `gcc` for Python packages with C extensions, or the .NET SDK (see `bonus-dotnet`, where the final image is a fraction of the SDK's size). Even here, the real wins are the **non-root user** and the **health check**.

Scan for known vulnerabilities (Docker Scout comes with Docker Desktop):
```powershell
docker scout quickview demo-api:prod
```

Clean up:
```powershell
docker rm -f api-prod
```
```powershell
docker system df
```
```powershell
docker system prune
```
