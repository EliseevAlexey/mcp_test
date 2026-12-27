
# Build GitHub MCP Server
FROM golang:1.27.4-alpine AS builder

RUN apk add --no-cache git

WORKDIR /build

ARG MCP_VERSION=main

RUN git clone \
    --depth 1 \
    --branch ${MCP_VERSION} \
    https://github.com/github/github-mcp-server.git .

RUN CGO_ENABLED=0 go build \
    -trimpath \
    -ldflags="-s -w" \
    -o /github-mcp-server \
    ./cmd/github-mcp-server


# Runtime: Inspector + GitHub MCP
FROM node:22-alpine

RUN apk add --no-cache ca-certificates

RUN npm install -g @modelcontextprotocol/inspector

COPY --from=builder /github-mcp-server \
    /usr/local/bin/github-mcp-server

ENV HOST=0.0.0.0
ENV DANGEROUSLY_BIND_ALL_INTERFACES=true

ENTRYPOINT ["mcp-inspector"]

CMD [
    "/usr/local/bin/github-mcp-server",
    "stdio",
    "--toolsets",
    "repos,issues,pull_requests"
]
