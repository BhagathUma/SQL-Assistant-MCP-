def ask_database(question):
    import google.generativeai as genai
    from dotenv import load_dotenv

    import os

    from mcp_client import MCPClient

    # Load environment variables
    load_dotenv()

    # Configure Gemini
    genai.configure(
        api_key=os.getenv("GEMINI_API_KEY")
    )

    # Load Gemini model
    model = genai.GenerativeModel("gemini-2.5-flash")
    mcp_client = MCPClient()



    def get_database_schema():

        schema_text = ""

        # Get all tables
        tables = mcp_client.call_tool("get_tables")

        for table in tables:

            table_name = table[0]

            # Get schema for each table
            schema = mcp_client.call_tool(
                "get_table_schema",
                {
                    "table_name": table_name
                }
            )

            columns = []

            for column in schema:
                columns.append(column[1])

            schema_text += f"{table_name}({', '.join(columns)})\n"

        return schema_text




    # Clean markdown formatting
    def clean_sql(query):
        query = query.replace("```sql", "")
        query = query.replace("```", "")
        return query.strip()

    # User question
    
    database_schema = get_database_schema()
    # Prompt
    prompt = f"""
    You are a SQL assistant.

    Convert the user's question into SQL.

    Database tables:

    {database_schema}

    User Question:
    {question}

    Only return SQL query.
    Do not explain anything.
    """

    # Generate SQL
    response = model.generate_content(prompt)

    # Extract SQL
    sql_query = clean_sql(response.text)

    # Print SQL
    print("\nGenerated SQL:")
    print(sql_query)

    forbidden = ["DROP", "DELETE", "UPDATE", "INSERT"]

    if any(word in sql_query.upper() for word in forbidden):
        print("Unsafe query detected!")
        exit()

    # Execute SQL
    results = mcp_client.call_tool(
        "run_sql",
        {
            "query": sql_query
        }
    )

    explanation_prompt = f"""
    You are a helpful AI data analyst.

    User Question:
    {question}

    SQL Query:
    {sql_query}

    Database Results:
    {results}

    Explain the results in simple natural language.
    """

    explanation_response = model.generate_content(
        explanation_prompt
    )

    final_answer = explanation_response.text

    return final_answer