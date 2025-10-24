FROM mcr.microsoft.com/dotnet/sdk:9.0 AS build
WORKDIR /src
COPY . .
RUN dotnet new console -n MarkdigRunner -o app --force && \
    dotnet add /src/app/MarkdigRunner.csproj package Markdig && \
    rm -f /src/app/Program.cs && \
    cp /src/Program.cs /src/app/Program.cs && \
    dotnet publish /src/app -c Release -o /out

FROM mcr.microsoft.com/dotnet/runtime:9.0
RUN apt-get update && apt-get install -y time && rm -rf /var/lib/apt/lists/*
COPY --from=build /out /app
WORKDIR /
COPY runner /runner
RUN chmod +x /runner
ENTRYPOINT ["/runner"]
