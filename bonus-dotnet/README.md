# Bonus: the same ideas in .NET

A minimal ASP.NET Core API with a multi-stage Dockerfile. Compare it with `step-5-best-practices/Dockerfile`:

| Python | .NET |
|---|---|
| `COPY requirements.txt` → `pip install` | `COPY *.csproj` → `dotnet restore` |
| `COPY . .` | `COPY . .` → `dotnet publish` |
| Final stage: `python:3.12-slim` | Final stage: `dotnet/aspnet` (runtime only, no SDK) |
| Our own `useradd appuser` | Built-in `USER app` |

```powershell
cd bonus-dotnet
```
```powershell
docker build -t demo-dotnet .
```
```powershell
docker run -d -p 8080:8080 --name dotnet-api demo-dotnet
```
Open http://localhost:8080

```powershell
docker images mcr.microsoft.com/dotnet/sdk
```
```powershell
docker images demo-dotnet
```
The SDK stage is huge, but the final image only contains the runtime.

```powershell
docker rm -f dotnet-api
```

> Tip: Visual Studio's **Add → Docker Support** generates a very similar Dockerfile.
