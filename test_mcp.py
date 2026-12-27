import json
import subprocess

process = subprocess.Popen(
    [
        "/Users/alexey/Documents/projects/github-mcp-server/github-mcp-server",
        "stdio",
        "--toolsets",
        "repos,issues,pull_requests",
    ],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
    bufsize=1,
)


def send(message):
    process.stdin.write(json.dumps(message) + "\n")
    process.stdin.flush()


def receive():
    return json.loads(process.stdout.readline())


# 1. Initialize MCP session
send({
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2025-03-26",
        "capabilities": {},
        "clientInfo": {
            "name": "manual-test-client",
            "version": "1.0.0",
        },
    },
})

response = receive()
print("\n=== INITIALIZE ===")
print(json.dumps(response, indent=2))

# 2. Complete initialization handshake
send({
    "jsonrpc": "2.0",
    "method": "notifications/initialized",
})

# 3. Discover available tools
send({
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list",
    "params": {},
})

tools_response = receive()

print("\n=== AVAILABLE TOOLS ===")
for tool in tools_response["result"]["tools"]:
    print(f"- {tool['name']}: {tool['description']}")

# 4. Execute a real GitHub operation
send({
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tools/call",
    "params": {
        "name": "search_repositories",
        "arguments": {
            "query": "github-mcp-server"
        },
    },
})

result = receive()

print("\n=== GITHUB API RESULT ===")
print(json.dumps(result, indent=2))

process.terminate()
process.wait()
