from langchain_core.tools import tool

import db

@tool
def list_tables()->str:
    """This tool is called first to check what data exist"""
    return ", ".join(db.list_tables())


@tool
def describe_table(table_name:str) -> str:
    """Show the column and there types for one table. call this before writing
    SQL so you use real column names. Pass a single table name from iist_table"""

    try:
        return db.get_schema(table_name)
    except db.DatabaseError as e:
        return str(e)

@tool
def run_sql_query(query: str) -> str:
    """
    Run a read-only SQL SELECT against the database and return the rows.
    Only a single SELECT is allowed. Always check the
    schema with describe_table first so your column and table names are correct.
    """
    try:
        return db.run_query(query)
    except db.DatabaseError as e:
        return str(e)


TOOLS = [list_tables, describe_table, run_sql_query]
TOOL_MAP = {t.name: t for t in TOOLS}



if __name__ == "__main__":
    print("list_tables ->", list_tables.invoke({}))
    print()
    print("describe_table('products') ->")
    print(describe_table.invoke({"table_name": "products"}))
    print()
    print("run_sql_query(...) ->")
    print(run_sql_query.invoke(
        {"query": "SELECT category, COUNT(*) AS n FROM products GROUP BY category"}))
    print()
    print("a broken query should come back as text (not crash) ->")
    print(run_sql_query.invoke({"query": "SELECT * FROM nope"}))