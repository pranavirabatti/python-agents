
import asyncio
import os

from security_agent import security_agent


ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

PROJECT_PATH = os.path.join(ROOT_DIR, "sample-project")

SKILL_PATH = os.path.join(
    ROOT_DIR, "skills", "security-review", "SKILL.md"
)


async def main():

    with open(SKILL_PATH, "r", encoding="utf-8") as file:
        skill = file.read()

    results = await security_agent(PROJECT_PATH, skill)

    print("\n========== AI SECURITY FINDINGS ==========")

    for finding in results["ai_findings"]:
        print("\nFile:", finding["file"])
        print(finding["analysis"])

    print("\n========== STATIC SECURITY FINDINGS ==========")

    for finding in results["static_findings"]:
        print("\nFile:", finding["file"])
        print("Line:", finding["line"])
        print("Severity:", finding["severity"])
        print("Problem:", finding["problem"])
        print("Explanation:", finding["explanation"])


if __name__ == "__main__":
    asyncio.run(main())
