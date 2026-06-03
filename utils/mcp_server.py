from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from omegaconf import OmegaConf
from pathlib import Path
from langchain.messages import HumanMessage
import os

load_dotenv(dotenv_path=Path().parent.resolve() / ".env")
MCP_SERVER_CONFIGS = {
    "neo4j-cypher": {
        "command": "uvx",
        "args": ["mcp-neo4j-cypher@0.3.0", "--transport", "stdio"],
        "transport": "stdio",
        "env": {
            "NEO4J_URI": os.environ["CONN"],
            "NEO4J_USERNAME": os.environ["USERNAME"],
            "NEO4J_PASSWORD": os.environ["PASSWORD"],
            "NEO4J_DATABASE": os.environ["DB"],
            "OPENAI_API_KEY": os.environ["OPENAI_API_KEY"],
        },
    }
}
path = Path().parent.resolve() / "configs/config.yml"
config = OmegaConf.load(path)
llm = ChatOpenAI(model="gpt-4.1")


async def get_tools():
    client = MultiServerMCPClient(config.neo4j.mcp_server)
    # client = MultiServerMCPClient(MCP_SERVER_CONFIGS)
    tools = await client.get_tools()
    agent = create_agent(model=llm, tools=tools)
    res = await agent.ainvoke([HumanMessage(content="Show me the schema of the graph")])
    for i in res["messages"]:
        i.pretty_print()


asyncio.run(get_tools())
