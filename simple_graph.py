import os
from dotenv import load_dotenv
from langgraph.graph import StateGraph, MessagesState
from langgraph.graph.message import add_messages
from typing import Annotated, TypedDict

# Load API key from .env
load_dotenv()

# Define the state type (just messages)
class MyState(TypedDict):
    messages: Annotated[list, add_messages]

# A simple node that replies with a fixed message
def greet_node(state: MyState) -> MyState:
    return {"messages": [("ai", "Hello from your first LangGraph node!")]}

# Build the graph
builder = StateGraph(MyState)
builder.add_node("greet", greet_node)
builder.set_entry_point("greet")
builder.set_finish_point("greet")
graph = builder.compile()

# Run the graph
initial_state = {"messages": [("user", "Hi, agent!")]}
print("Running graph...")
for event in graph.stream(initial_state):
    print(event)

print("\n✅ Done. If you see a message from 'ai', Day 1 is successful.")
