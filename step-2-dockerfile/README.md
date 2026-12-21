# Step 2: Containerize our own FastAPI app

Files:
- `main.py`: a tiny FastAPI app
- `requirements.txt`: its dependencies
- `Dockerfile`: the recipe (good layer order)
- `Dockerfile.bad`: the same recipe with bad layer order, used for the caching demo
- `.dockerignore`: what *not* to send to the build

## 1. Build the image
```powershell
cd step-2-dockerfile
```
```powershell
docker build -t demo-api:1.0 .
```

## 2. Run it
```powershell
docker run -d -p 8000:8000 --name api demo-api:1.0
```
- http://localhost:8000: note the `hostname` field, which is the container ID
- http://localhost:8000/docs: FastAPI's Swagger UI works too

## 3. Run several copies
```powershell
docker run -d -p 8001:8000 --name api2 -e APP_VERSION=2.0 demo-api:1.0
```
Open http://localhost:8001 and you get a different hostname and version **from the same image**. Configuration comes in through environment variables.

## 4. Layer caching demo
1. Edit the message in `main.py`.
2. Run `docker build -t demo-api:1.1 .` and notice the `pip install` step shows **CACHED**, so the build is fast.
3. Now build the bad version:
   ```powershell
   docker build -f Dockerfile.bad -t demo-api:bad .
   ```
   Edit `main.py` again and rebuild with `Dockerfile.bad`. pip reinstalls everything **every time**.

Rule: **put what changes least at the top, and what changes most at the bottom.**

## 5. Clean up
```powershell
docker rm -f api api2
```
