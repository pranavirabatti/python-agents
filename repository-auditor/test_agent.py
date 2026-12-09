
import asyncio

from agents import code_analysis_agent

PROJECT_PATH = r"C:\Users\Admin\Desktop\Agents\python-agents"

SKILL_PATH = (
    r"C:\Users\Admin\Desktop\Agents\python-agents"
    r"\skills\code-review\SKILL.md"
)


async def main():

    with open(SKILL_PATH, "r", encoding="utf-8") as file:
        skill = file.read()

    results = await code_analysis_agent(
        PROJECT_PATH,
        skill
    )

    print("\n========== CODE REVIEW RESULTS ==========")

    for result in results:
        print("\nFile:", result["file"])
        print(result["analysis"])


if __name__ == "__main__":
    asyncio.run(main())
