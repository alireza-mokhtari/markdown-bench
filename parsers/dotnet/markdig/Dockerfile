FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY . .
RUN dotnet new console -n MarkdigRunner -o app --force && \
    dotnet add app/app.csproj package Markdig && \
    rm -f app/Program.cs && \
    cp Program.cs app/Program.cs && \
    dotnet publish app -c Release -o /out

FROM mcr.microsoft.com/dotnet/runtime:8.0
COPY --from=build /out /app
WORKDIR /
ENTRYPOINT ["/app/app"]
