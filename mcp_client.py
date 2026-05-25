from tools.execute_sql import execute_sql
from tools.schema_tools import list_tables
from tools.schema_tools import describe_table

class MCPClient:

    def call_tool(self, tool_name, arguments=None):

        if arguments is None:
            arguments = {}

        if tool_name == "run_sql":
            return execute_sql(arguments["query"])

        elif tool_name == "get_tables":
            return list_tables()

        elif tool_name == "get_table_schema":
            return describe_table(arguments["table_name"])

        else:
            return "Unknown tool"