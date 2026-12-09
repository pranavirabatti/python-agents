
import asyncio
import os

from manager import manager_agent


ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

PROJECT_PATH = os.path.join(
    ROOT_DIR,
    "sample-project"
)


def load_skill(skill_name):

    skill_path = os.path.join(
        ROOT_DIR,
        "skills",
        skill_name,
        "SKILL.md"
    )

    with open(skill_path, "r", encoding="utf-8") as file:
        return file.read()


async def main():

    print("\n========== REPOSITORY AUDITOR ==========")

    skills = {
        "code": load_skill("code-review"),
        "security": load_skill("security-review"),
        "architecture": load_skill("architecture-review")
    }

    report_path = await manager_agent(
        PROJECT_PATH,
        skills
    )

    print("\n========== EXECUTION COMPLETED ==========")
    print("Final report:", report_path)


if __name__ == "__main__":
    asyncio.run(main())
