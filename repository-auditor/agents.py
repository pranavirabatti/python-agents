
import asyncio
import ollama

from project_tools import (
    list_project_files,
    read_file
)

MODEL = "qwen3:0.6b"


async def code_analysis_agent(project_path, skill):

    print("\n[Code Analysis Agent] Started")

    files = list_project_files(project_path)

    python_files = [
        file for file in files
        if file.endswith(".py")
    ]

    findings = []

    for filename in python_files:

        print(f"[Code Analysis Agent] Inspecting {filename}")

        code = read_file(project_path, filename)

        prompt = f"""
        {skill}

        You are reviewing a real Python source file.

        FILE: {filename}

        SOURCE CODE:
        {code}

        STRICT REVIEW RULES:

        1. Read the complete source code before reporting an issue.
        2. Do not invent bugs or missing implementations.
        3. A function is implemented if it contains executable statements,
        such as return, assignment, or function calls.
        4. Do not report a function as unimplemented just because it
        contains a simple implementation.
        5. Check whether a variable or function is actually undefined
        before reporting a NameError.
        6. Report division by zero only when the source provides evidence.
        7. Do not report the same issue multiple times.
        8. Use exact line numbers from the provided source code.
        9. Include the exact code responsible for the issue.
        10. If you cannot confirm an issue, do not report it.

        OUTPUT FORMAT:

        Finding:
        Severity: Critical/High/Medium/Low
        Line:
        Problem:
        Evidence:
        Explanation:
        Suggested fix:

        If no confirmed issues exist, respond:
        No confirmed issues found.

        Do not create hypothetical findings.
        """

        response = await asyncio.to_thread(
            ollama.generate,
            model=MODEL,
            prompt=prompt,
            think=False,
            options={
                "temperature": 0.1,
                "num_predict": 300
            }
        )

        findings.append({
            "file": filename,
            "analysis": response["response"]
        })

    print("[Code Analysis Agent] Finished")

    return findings
