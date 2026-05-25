from mcp.server.fastmcp import FastMCP

from tools.execute_sql import execute_sql
from tools.schema_tools import list_tables
from tools.schema_tools import describe_table

# Create MCP server
mcp = FastMCP("AI SQL Assistant")   

@mcp.tool()
def run_sql(query: str):
    """
    Execute SQL query on database
    """
    return execute_sql(query)

@mcp.tool()
def get_tables():
    """
    Get all database tables
    """
    return list_tables()

@mcp.tool()
def get_table_schema(table_name: str):
    """
    Get schema for table
    """
    return describe_table(table_name)

if __name__ == "__main__":
    mcp.run()