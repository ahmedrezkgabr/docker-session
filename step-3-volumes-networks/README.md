# Step 3: Data and networking

## Part A: Data disappears with the container

```powershell
docker run -d --name pg -e POSTGRES_PASSWORD=secret postgres:17-alpine
```
Wait a few seconds for it to start, then:
```powershell
docker exec -it pg psql -U postgres -c "CREATE TABLE talks(title text); INSERT INTO talks VALUES ('Docker 101');"
```
```powershell
docker exec -it pg psql -U postgres -c "SELECT * FROM talks;"
```
```powershell
docker rm -f pg
```
Run it again, and the table is **gone**.

## Part B: A named volume keeps the data

```powershell
docker volume create pgdata
```
```powershell
docker run -d --name pg -e POSTGRES_PASSWORD=secret -v pgdata:/var/lib/postgresql/data postgres:17-alpine
```
Create the table again (the same commands as Part A), then:
```powershell
docker rm -f pg
```
```powershell
docker run -d --name pg -e POSTGRES_PASSWORD=secret -v pgdata:/var/lib/postgresql/data postgres:17-alpine
```
```powershell
docker exec -it pg psql -U postgres -c "SELECT * FROM talks;"
```
The data **survived**, because the container was replaced but the volume wasn't.

```powershell
docker volume ls
```
```powershell
docker volume inspect pgdata
```

## Part C: A bind mount for local development

A bind mount maps a **folder on your laptop** into the container, so edits show up without a rebuild.

```powershell
cd ..\step-2-dockerfile
```
```powershell
docker run -d -p 8000:8000 --name api-dev -v "${PWD}:/app" demo-api:1.0 uvicorn main:app --host 0.0.0.0 --reload
```
Edit `main.py`, save it, and refresh http://localhost:8000. The change is live.

> Rule of thumb: **volumes** hold data Docker manages (databases). **Bind mounts** share your source code during development.

## Part D: Containers find each other by name

```powershell
docker network create demo-net
```
```powershell
docker run -d --name db --network demo-net -e POSTGRES_PASSWORD=secret postgres:17-alpine
```
```powershell
docker run --rm --network demo-net -e PGPASSWORD=secret postgres:17-alpine psql -h db -U postgres -c "SELECT 'connected by name!';"
```

The second container reached the first one using the hostname **`db`**. Docker provides DNS on user-defined networks. No IP addresses needed.

## Clean up
```powershell
docker rm -f pg db api-dev
```
```powershell
docker network rm demo-net
```
```powershell
docker volume rm pgdata
```

Typing all these flags by hand gets painful, and that's why Step 4 uses **Compose**.
