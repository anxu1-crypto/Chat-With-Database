import os
from dotenv import load_dotenv
from langchain_core.messages import (SystemMessage, HumanMessage, AIMessage,
                                     ToolMessage)

from tools import TOOLS, TOOL_MAP   # you built these in tools.py

load_dotenv()
MODEL = "llama-3.1-8b-instant"
MAX_STEPS = 8   # tools will be caled 8 times to solve query if not solved
#it will show cannot solve

SYSTEM_PROMPT = (
    "You are a helpful data analyst for an online store. You answer questions by "
    "querying a SQLite database with the tools provided. Follow this process:\n"
    "1. Call list_tables to see what tables exist.\n"
    "2. Call describe_table on the tables you need, to learn the exact columns.\n"
    "3. Call run_sql_query with a single read-only SELECT to get the data.\n"
    "4. Read the rows and answer the user in plain English with the numbers.\n"
    "Never invent table or column names -- always check with the tools first. "
    "If a query errors, read the error and try a corrected query."
)


def answer_question(model, question, chat_history=None ,verbose=True, on_tool=None):
    """
    Run the tool-calling loop and return the model's final text answer.

    on_tool: optional callback(name, args, result) fired for each tool call.
    The Streamlit app uses it to show the agent's steps; the CLI uses verbose.
    """
    # Start the conversation: the system instructions + the user's question.
    messages = [SystemMessage(content=SYSTEM_PROMPT)]

    for message in chat_history or []:
        if message["role"] == "user":
            messages.append(HumanMessage(content=message["content"]))
        else:
            messages.append(AIMessage(content=message["content"]))

    messages.append(HumanMessage(content=question))


    for _ in range(MAX_STEPS):
        ai = model.invoke(messages)
        messages.append(ai)
        if not ai.tool_calls:
            return ai.content
        for call in ai.tool_calls:
            result = TOOL_MAP[call["name"]].invoke(call["args"])
            messages.append(ToolMessage(content=str(result),
            tool_call_id = call["id"]))

    

def build_model():
    """Return a Groq model bound to our DB tools (requires GROQ_API_KEY)."""
    from langchain_groq import ChatGroq
    return ChatGroq(model=MODEL, temperature=0).bind_tools(TOOLS)









if __name__ == "__main__":
    if os.getenv("GROQ_API_KEY"):
        model = build_model()
        demo_questions = [
            "How many customers are from Pune?",
            "Which product category has the most products?",
            "What are our 3 most expensive products?",
        ]
        print("Using real Groq model.\n")
   
    for q in demo_questions:
        print(f"Q: {q}")
        print(f"A: {answer_question(model, q)}\n")

