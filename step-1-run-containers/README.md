# Step 1: Run other people's containers

Goal: see that you can run software **without installing it**.

## 1. Hello world
```powershell
docker run hello-world
```
Docker looks for the image locally, doesn't find it, **pulls** it from Docker Hub, creates a container, runs it, and the container exits.

## 2. A web server in one command
```powershell
docker run -d -p 8080:80 --name web nginx
```
- `-d`: run in the background (detached)
- `-p 8080:80`: port 8080 on my laptop goes to port 80 in the container
- `--name web`: a friendly name instead of a random one

Open http://localhost:8080

## 3. Look around
```powershell
docker ps
```
```powershell
docker logs web
```
```powershell
docker logs -f web
```
(refresh the browser and watch the logs, then Ctrl+C)

## 4. Go inside the container
```powershell
docker exec -it web sh
```
Inside the container:
```sh
cat /etc/os-release      # it's a different Linux distro from your host
ls /usr/share/nginx/html
echo "<h1>Hello from inside the container</h1>" > /usr/share/nginx/html/index.html
exit
```
Refresh the browser. Then ask: **what happens to this change if I delete the container?**

## 5. Stop, start, delete
```powershell
docker stop web
```
```powershell
docker ps -a
```
```powershell
docker start web
```
```powershell
docker rm -f web
```
Run it again with `docker run ...` and the change is gone. **Containers are disposable.** (Step 3 shows how to keep data.)

## 6. A database you never installed
```powershell
docker run -d --name pg -e POSTGRES_PASSWORD=secret -p 5432:5432 postgres:17-alpine
```
```powershell
docker exec -it pg psql -U postgres -c "SELECT version();"
```
```powershell
docker rm -f pg
```

## 7. Images
```powershell
docker images
```
```powershell
docker image history nginx
```
Each line is a **layer**. Step 2 explains why that matters.
