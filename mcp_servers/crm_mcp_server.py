from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("CRM MCP Server")

@mcp.tool()
def validate_customer(mobile: str):

    print("✅ MCP LOG: validate_customer called with", mobile)

    response = requests.post(
        "http://localhost:9001/validate_customer",
        params={"mobile": mobile}
    )

    return response.json()

if __name__ == "__main__":
    print("🚀 CRM MCP Server started")
    mcp.run()