
import asyncio
import json
import os
import sys

import ollama

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


MODEL = "qwen3:0.6b"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SKILL_PATH = os.path.join(
    BASE_DIR,
    "skills",
    "insurance-claim-review",
    "SKILL.md"
)

async def main():

    # 1. Load the Agent Skill
    with open(SKILL_PATH, "r", encoding="utf-8") as file:
        skill_instructions = file.read()

    print("Insurance Claim Agent started!")

    # 2. Connect to the MCP server
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[
            os.path.join(BASE_DIR, "claims_server.py")
        ]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # 3. Discover available MCP tools
            tools = await session.list_tools()

            print("\nAvailable MCP tools:")
            for tool in tools.tools:
                print("-", tool.name)

            user_task = input("\nWhat should I do? ")

            # 4. Give skill instructions and MCP tool to Qwen
            messages = [
                {
                    "role": "system",
                    "content": skill_instructions
                },
                {
                    "role": "user",
                    "content": user_task
                }
            ]

            ollama_tools = [
                {
                    "type": "function",
                    "function": {
                        "name": "get_claim",
                        "description": "Retrieve insurance claim details",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "claim_id": {
                                    "type": "string"
                                }
                            },
                            "required": ["claim_id"]
                        }
                    }
                }
            ]

            # 5. Ask the model to decide whether to call the tool
            response = await asyncio.to_thread(
                ollama.chat,
                model=MODEL,
                messages=messages,
                tools=ollama_tools
            )

            tool_calls = response["message"].get("tool_calls") or []

            if tool_calls:

                for call in tool_calls:

                    tool_name = call["function"]["name"]
                    arguments = call["function"]["arguments"]

                    print(f"\nCalling MCP tool: {tool_name}")

                    # 6. Execute the MCP tool
                    result = await session.call_tool(
                        tool_name,
                        arguments=arguments
                    )

                    tool_result = result.content[0].text

                    print("MCP tool completed!")

                    messages.append(response["message"])

                    messages.append({
                        "role": "tool",
                        "content": tool_result
                    })

                # 7. Send tool result back to Qwen
                final_response = await asyncio.to_thread(
                    ollama.chat,
                    model=MODEL,
                    messages=messages
                )

                print("\n========== CLAIM REPORT ==========")
                print(final_response["message"]["content"])

            else:
                print("\nAgent response:")
                print(response["message"]["content"])


if __name__ == "__main__":
    asyncio.run(main())
