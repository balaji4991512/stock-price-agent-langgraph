# stock_server.py (example, running as MCP server)

from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("StockServer")

@mcp.tool()
def get_stock_price(symbol: str) -> float:
    """Return live stock price for a given symbol."""
    # Example: call a real API here, or your DB
    # response = requests.get(...)
    # return response.json()["price"]
    prices = {
        "MSFT": 200.3,
        "AAPL": 100.4,
        "AMZN": 150.0,
        "RIL": 87.6,
    }
    return prices.get(symbol, 0.0)

if __name__ == "__main__":
    # simplest dev option: stdio transport
    mcp.run(transport="stdio")
