FROM golang:1.22-alpine AS build
WORKDIR /src
COPY . .
RUN go mod init blackfridayrunner || true \
    && go get github.com/russross/blackfriday/v2 \
    && go build -o /runner ./main.go
FROM alpine:3.20
COPY --from=build /runner /runner
COPY runner.sh /runner.sh
RUN chmod +x /runner.sh
ENTRYPOINT ["/runner.sh"]
