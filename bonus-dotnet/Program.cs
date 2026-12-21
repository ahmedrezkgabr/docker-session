var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/", () => new
{
    message = "Hello from .NET inside a container!",
    hostname = Environment.MachineName,
    version = Environment.GetEnvironmentVariable("APP_VERSION") ?? "1.0"
});

app.MapGet("/health", () => new { status = "ok" });

app.Run();
