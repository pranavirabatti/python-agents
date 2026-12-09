
import asyncio
import ollama

from project_tools import list_project_files, read_file
from security_static_analysis import find_security_issues

MODEL = "qwen3:0.6b"


async def security_agent(project_path, skill):

    print("\n[Security Agent] Started")

    # Task 1: AI security review
    print("\n[Security Agent] Running AI Security Review...")

    files = list_project_files(project_path)

    python_files = [
        filename for filename in files
        if filename.endswith(".py")
    ]

    ai_findings = []

    for filename in python_files:

        print(f"[Security Agent] AI inspecting {filename}")

        code = read_file(project_path, filename)

        prompt = f"""
You are a Python application security reviewer.

Follow these instructions:

{skill}

Review this source code for security vulnerabilities.

File: {filename}

Source code:
{code}

Report only findings supported by code evidence.
If no confirmed issues exist, say:
No confirmed security vulnerabilities found.
"""

        response = await asyncio.to_thread(
            ollama.generate,
            model=MODEL,
            prompt=prompt,
            think=False,
            options={
                "temperature": 0.1,
                "num_predict": 400
            }
        )

        ai_findings.append({
            "file": filename,
            "analysis": response["response"]
        })

    # Task 2: Static security analysis
    print("\n[Security Agent] Running Static Security Analysis...")

    static_findings = await asyncio.to_thread(
        find_security_issues,
        project_path
    )

    # Task 3: Collect results
    print("\n[Security Agent] Collecting Security Findings...")

    print("AI findings received:", len(ai_findings))
    print("Static security findings received:", len(static_findings))

    print("\n[Security Agent] Finished")

    return {
        "ai_findings": ai_findings,
        "static_findings": static_findings
    }
