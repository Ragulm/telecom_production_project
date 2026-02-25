from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("Order MCP Server")

@mcp.tool()
def create_order(customer_id: str, plan: str):

    print("🔥 MCP LOG: create_order tool called")
    print("customer_id:", customer_id)
    print("plan:", plan)

    response = requests.post(
        "http://localhost:9002/create_order",
        params={
            "customer_id": customer_id,
            "plan": plan
        }
    )

    print("🔥 MCP LOG: API response:", response.json())

    return response.json()


if __name__ == "__main__":

    print("🚀 Order MCP Server STARTED successfully")

    mcp.run()