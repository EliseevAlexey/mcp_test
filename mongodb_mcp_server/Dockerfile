FROM node:22-alpine

RUN npm install -g \
    @modelcontextprotocol/inspector \
    mongodb-mcp-server

ENV HOST=0.0.0.0
ENV DANGEROUSLY_BIND_ALL_INTERFACES=true
ENV MCP_AUTO_OPEN_ENABLED=false

ENTRYPOINT ["mcp-inspector"]
