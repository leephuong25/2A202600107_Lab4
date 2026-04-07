from typing import Annotated
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage

from tools import search_flights, search_hotels, calculate_budget
from dotenv import load_dotenv

load_dotenv()

# ================== LOAD PROMPT ==================
with open("system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()


# ================== STATE ==================
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]


# ================== TOOLS ==================
tools_list = [search_flights, search_hotels, calculate_budget]

llm = ChatOpenAI(model="gpt-4o-mini")

llm_with_tools = llm.bind_tools(
    tools_list,
    tool_choice="auto"
)


# ================== AGENT NODE ==================
def agent_node(state: AgentState):
    messages = state["messages"]

    if not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages

    response = llm_with_tools.invoke(messages)

    return {"messages": [response]}


# ================== ROUTER ==================
def route_tools(state: AgentState):
    last_message = state["messages"][-1]

    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return END


# ================== GRAPH ==================
builder = StateGraph(AgentState)

builder.add_node("agent", agent_node)

tool_node = ToolNode(tools_list)
builder.add_node("tools", tool_node)

builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", route_tools)
builder.add_edge("tools", "agent")

graph = builder.compile()


# ================== CLI (MEMORY FIXED) ==================
if __name__ == "__main__":
    print("=" * 60)
    print("TravelBuddy - Trợ lý Du lịch Thông minh (LangGraph)")
    print("Gõ 'quit' để thoát")
    print("=" * 60)

    chat_history = []  

    while True:
        user_input = input("\nBạn: ").strip()
        if user_input.lower() in ("quit", "exit", "q"):
            break

        # lưu user message
        chat_history.append(("human", user_input))

        # gọi graph với FULL history
        result = graph.invoke({"messages": chat_history})

        final_message = result["messages"][-1]

        # lưu AI response
        chat_history.append(("ai", final_message.content))

        print(f"\nTravelBuddy: {final_message.content}")