from typing import cast, Any
import aiosqlite

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from langchain_community.tools import YouTubeSearchTool

from config import MODEL_NAME, TEMPERATURE, SYSTEM_PROMPT, DB_PATH, MCP_SERVERS


async def create_food_agent():
    conn = await aiosqlite.connect(DB_PATH)
    checkpointer = AsyncSqliteSaver(conn)

    model = ChatOpenAI(model=MODEL_NAME, temperature=TEMPERATURE)

    client = MultiServerMCPClient(cast(dict[str, Any], MCP_SERVERS))

    mcp_tools = await client.get_tools()

    print("로드된 MCP 도구:", [tool.name for tool in mcp_tools])

    youtube_tool = YouTubeSearchTool()
    all_tools = mcp_tools + [youtube_tool]

    print("전체 도구:", [tool.name for tool in all_tools])

    agent = create_agent(
        model=model,
        tools=all_tools,
        checkpointer=checkpointer,
        system_prompt=SYSTEM_PROMPT
    )

    return agent
async def run_agent(agent, query, thread_id):
    config = {"configurable": {"thread_id": thread_id}}

    full_response = ""

    async for chunk in agent.astream(
        {"messages": [{"role": "user", "content": query}]},
        config=config,
        stream_mode="values"
    ):
        if "messages" not in chunk:
            continue

        latest_msg = chunk["messages"][-1]

        if latest_msg.__class__.__name__ == "AIMessage":
            if latest_msg.content and latest_msg.response_metadata.get("finish_reason") != "tool_calls":
                full_response = latest_msg.content

    return full_response