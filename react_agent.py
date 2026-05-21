import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import create_agent
#from langgraph.prebuilt import create_react_agent

# Load environment variables (OPENAI_API_KEY)
load_dotenv()

# Define a simple tool
@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers together."""
    return a * b

# List of tools the agent can use
tools = [multiply]

# Initialize the LLM (using a cheap/fast model)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Create the ReAct agent
agent = create_agent(llm, tools)

# Test the agent
if __name__ == "__main__":
    user_query = "What is 123 times 456?"
    print(f"User: {user_query}")
    
    # Invoke the agent
    response = agent.invoke({"messages": [("user", user_query)]})
    
    # Print the final answer
    final_message = response["messages"][-1].content
    print(f"Agent: {final_message}")
