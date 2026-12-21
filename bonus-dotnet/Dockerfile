# ---------- Stage 1: build with the full SDK (~1.3 GB) ----------
FROM mcr.microsoft.com/dotnet/sdk:10.0 AS build
WORKDIR /src

# Restore first, so the NuGet packages layer is cached (same idea as requirements.txt)
COPY DemoApi.csproj .
RUN dotnet restore

COPY . .
RUN dotnet publish -c Release -o /app/publish --no-restore

# ---------- Stage 2: run with the small ASP.NET runtime (~340 MB) ----------
FROM mcr.microsoft.com/dotnet/aspnet:10.0 AS runtime
WORKDIR /app
COPY --from=build /app/publish .

# .NET 8+ images listen on 8080 and ship with a non-root "app" user
USER app
EXPOSE 8080
ENTRYPOINT ["dotnet", "DemoApi.dll"]
