
import asyncio
import ollama
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

async def main():

    # Start the MCP server
    server = StdioServerParameters(
        command=sys.executable,
        args=[os.path.join(BASE_DIR, "calculator_server.py")]
    )

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:

            # Connect to MCP server
            await session.initialize()

            # Discover available tools
            tools = await session.list_tools()

            # Convert MCP tools into Ollama tool format
            ollama_tools = [
                {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description or "",
                        "parameters": tool.inputSchema
                    }
                }
                for tool in tools.tools
            ]

            # Ask AI
            question = input("Ask something: ")

            response = ollama.chat(
                model="qwen3:0.6b",
                messages=[{"role": "user", "content": question}],
                tools=ollama_tools
            )

            # Execute requested MCP tool
            for call in response["message"].get("tool_calls", []):
                result = await session.call_tool(
                    call["function"]["name"],
                    arguments=call["function"]["arguments"]
                )

                print("Tool result:", result.content)

            if not response["message"].get("tool_calls"):
                print("AI:", response["message"]["content"])


asyncio.run(main())


# Ask question - Use the calculator tool to add 20 and 30.