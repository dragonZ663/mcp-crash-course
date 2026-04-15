import asyncio
import os

from dotenv import load_dotenv
from openai import api_key
from pydantic import SecretStr
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama

load_dotenv()

api_key = os.environ.get("ALIBABA_API_KEY")

""" llm = ChatOpenAI(
    model="qwen3.6-plus",
    base_url=os.environ.get("ALIBABA_BASE_URL"),
    api_key=(
        SecretStr(api_key)
        if api_key
        else None
    ),
) """

llm = ChatOllama(model="gemma4:e4b")

stdio_server_params = StdioServerParameters(
    command="python",
    args=["E:/dragon/Udemy/mcp-crash-course/servers/math_server.py"]
)

async def main():
    print("Hello from mcp-crash-course!")
    # 根据 stdio_server_params 启动并连接 MCP 子进程。async with 会在退出时自动清理连接资源
    async with stdio_client(stdio_server_params) as (read, write):
        # 用上面的读写流创建 MCP 客户端会话 session，后续通过它和 MCP 服务通信；
        async with ClientSession(read, write) as session:
            # 向 MCP 服务发送初始化请求，完成握手和能力协商；这是正式调用工具前的必要步骤。
            await session.initialize()
            print("Initialized")

            # 从当前 MCP 会话中拉取并封装可用工具，供agent调用
            tools = await load_mcp_tools(session)

            agent = create_agent(llm, tools)
            res = await agent.ainvoke({"messages": [HumanMessage("What's 54 + 2 * 3 ?")]})
            print(res["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
