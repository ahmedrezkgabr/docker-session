# Step 4: Docker Compose, the whole stack in one command

Three services, defined in `compose.yaml`:

| Service | What it is | Image |
|---|---|---|
| `api`   | Our FastAPI Notes API | built from `./api/Dockerfile` |
| `db`    | PostgreSQL, stores the notes | `postgres:17-alpine` |
| `cache` | Redis, counts visits | `redis:7-alpine` |

## 1. Start everything
```powershell
cd step-4-compose
```
```powershell
docker compose up -d --build
```
```powershell
docker compose ps
```

## 2. Try it
- http://localhost:8000: refresh a few times and watch `visits` go up (Redis)
- http://localhost:8000/docs: use **POST /notes** to add notes, then **GET /notes** (Postgres)

Or from PowerShell:
```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:8000/notes -ContentType "application/json" -Body '{"text":"Docker is fun"}'
```
```powershell
Invoke-RestMethod http://localhost:8000/notes
```

## 3. Logs
```powershell
docker compose logs -f api
```

## 4. Live code reload
```powershell
docker compose watch
```
Edit `api/main.py`, save, and refresh the browser. Change `requirements.txt` and Compose rebuilds the image automatically.

## 5. Scale the API (optional)
Remove the `ports:` mapping first (two containers can't both take port 8000), then run `docker compose up -d --scale api=3` to show three copies.

## 6. Stop
```powershell
docker compose down
```
Run `docker compose up -d` again and **your notes are still there** (the `pgdata` volume).

```powershell
docker compose down -v
```
`-v` also deletes the volumes, so the data is gone.
