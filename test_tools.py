from tools.execute_sql import execute_sql
from tools.schema_tools import list_tables
from tools.schema_tools import describe_table

print("Tables:")
print(list_tables())

print("\nCustomers:")
print(execute_sql("SELECT * FROM customers"))

print("\nOrders Schema:")
print(describe_table("orders"))