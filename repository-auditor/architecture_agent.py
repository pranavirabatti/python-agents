
import asyncio
import ollama

from project_tools import list_project_files, read_file

MODEL = "qwen3:0.6b"


async def architecture_agent(project_path, skill):

    print("\n[Architecture Agent] Started")

    files = list_project_files(project_path)

    python_files = [
        filename for filename in files
        if filename.endswith(".py")
    ]

    findings = []

    for filename in python_files:

        print(f"[Architecture Agent] Inspecting {filename}")

        code = read_file(project_path, filename)

        prompt = f"""
You are a senior Python software architect.

Follow these instructions:

{skill}

Analyse this source file for architecture and maintainability problems.

File: {filename}

Source code:
{code}

Only report issues supported by evidence.
Do not invent problems.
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

        findings.append({
            "file": filename,
            "analysis": response["response"]
        })

    print("\n[Architecture Agent] Finished")

    return findings
