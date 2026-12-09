# Multi-Agent Repository Auditor

A Python-based multi-agent system that reviews a software repository using multiple AI agents and static analysis tools.

The project uses a locally running Ollama model (`qwen3:0.6b`) and Python asynchronous programming to coordinate specialist agents.

## 1. Project Overview

The Repository Auditor automatically reviews a target project from different perspectives.

It uses four analysis tasks:

1. **Code Review Agent** – Reviews code quality, bugs, and potential programming issues.
2. **Security Agent** – Reviews security vulnerabilities using AI and static security rules.
3. **Architecture Agent** – Reviews maintainability, modularity, and architectural concerns.
4. **Static Analysis** – Detects selected programming issues using Python AST.

A Manager Agent coordinates these tasks, collects their results, removes duplicate structured findings, and generates a Markdown report.

## 2. Architecture

```text
                 Manager Agent
                       |
          Delegates work asynchronously
                       |
       +---------------+---------------+
       |               |               |
   Code Review     Security        Architecture
      Agent          Agent            Agent
       |               |               |
       |          AI Security          |
       |          Static Analysis      |
       |               |               |
       +---------------+---------------+
                       |
                General Static
                   Analysis
                       |
                       v
              Collect Findings
                       |
                       v
              Deduplication
                       |
                       v
              Report Generator
                       |
                       v
             Markdown Report
```

## 3. Technologies Used

- Python
- Ollama
- Qwen 3 0.6B
- asyncio
- Pydantic
- Python AST
- Markdown

## 4. Project Structure

```text
python-agents/
│
├── venv/
│
├── repository-auditor/
│   ├── main.py
│   ├── manager.py
│   ├── agents.py
│   ├── security_agent.py
│   ├── architecture_agent.py
│   ├── static_analysis.py
│   ├── security_static_analysis.py
│   ├── finding_models.py
│   ├── project_tools.py
│   ├── report_generator.py
│   │
│   ├── reports/
│   │
│   ├── test_finding_models.py
│   ├── test_security_static_analysis.py
│   ├── test_static_analysis.py
│   └── test_deduplication.py
│
├── skills/
│   ├── code-review/
│   │   └── SKILL.md
│   ├── security-review/
│   │   └── SKILL.md
│   └── architecture-review/
│       └── SKILL.md
│
├── sample-project/
│   ├── app.py
│   ├── calculator.py
│   └── division_error.py
│
├── README.md
└── requirements.txt
```

## 5. How It Works

### Manager Agent

The Manager Agent is the coordinator.

It:
- Starts specialist agents.
- Delegates review tasks.
- Runs independent tasks asynchronously.
- Collects results.
- Handles agent execution failures.
- Combines structured findings.
- Removes duplicate structured findings.
- Generates the final report.

### Code Review Agent

Reads Python source files and sends them to the local language model for code review.

It returns observations about potential programming problems.

### Security Agent

Uses two approaches:

**AI Security Review**

Uses the language model to inspect source code for potential security vulnerabilities.

**Static Security Analysis**

Uses Python AST to identify selected dangerous function calls, including `eval()` and `exec()`.

### Architecture Agent

Reviews individual source files for:
- Separation of responsibilities.
- Modularity.
- Maintainability.
- Coupling.
- Error handling.
- Dependency management.

### General Static Analysis

Uses Python's AST module to detect selected patterns, including division by zero when a function call passes a literal zero to a parameter used as a divisor.

### Finding Models

Uses Pydantic to define a common structure for static findings.

Each structured finding contains:
- Agent name.
- Category.
- Severity.
- Status.
- File and line number.
- Problem.
- Evidence.
- Explanation.
- Suggested fix.
- Confidence score.

### Deduplication

The Manager Agent combines structured findings and identifies duplicates using:

- File name.
- Line number.
- Finding category.
- Normalized problem description.

When duplicates are found, it preserves the contributing agent names and combines useful evidence.

AI free-text observations are not deduplicated.

### Report Generator

Generates a Markdown report containing:
1. Executive Summary.
2. Code Review Findings.
3. Security AI Review.
4. Security Static Analysis.
5. Architecture Review.
6. General Static Analysis.
7. Review Limitations.

## 6. Skills

The project uses separate skill files for specialist agents.

```text
skills/
├── code-review/SKILL.md
├── security-review/SKILL.md
└── architecture-review/SKILL.md
```

Skills provide instructions and review criteria to the agents.

This makes it possible to change an agent's review approach without rewriting its Python implementation.

## 7. Running the Project

### Prerequisites

Install:
- Python
- Ollama
- The Qwen 3 0.6B model

Download the model:

```bash
ollama pull qwen3:0.6b
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

### Activate the virtual environment

From the project root:

```bat
venv\Scripts\activate
```

### Run the auditor

```bat
cd repository-auditor
python main.py
```

The final report is generated at:

```text
repository-auditor/reports/code_review_report.md
```

## 8. Running Tests

Run the individual tests from inside `repository-auditor`:

```bash
python test_finding_models.py
python test_security_static_analysis.py
python test_static_analysis.py
python test_deduplication.py
```

These tests cover:
- Structured finding validation.
- Security static analysis.
- General static analysis.
- Finding deduplication.

## 9. Important Concepts Demonstrated

This project demonstrates practical implementations of:

- AI agents.
- Multi-agent architecture.
- Manager and specialist agent patterns.
- Asynchronous execution with `asyncio`.
- Parallel task orchestration.
- Local LLM integration.
- Prompt engineering.
- Skill-based agent instructions.
- Static code analysis.
- Python AST.
- Structured outputs with Pydantic.
- Finding normalization and deduplication.
- Markdown report generation.
- Basic error handling.

## 10. Current Limitations

This is a learning project, not a production-ready security scanner.

Known limitations:

- Qwen 3 0.6B has limited reasoning and code-review accuracy.
- AI-generated findings can be incorrect, incomplete, or contradictory.
- AI findings are returned as free text rather than validated structured findings.
- Static analysis supports only implemented detection rules.
- Cross-file data-flow analysis is limited.
- Architecture analysis does not build a complete dependency graph.
- Deduplication applies to structured findings, not all AI-generated text.
- Confidence scores are heuristic values and are not calibrated probabilities.

Always manually verify findings before changing application code.

## 11. Future Improvements

Possible extensions:

- Support larger local and cloud-based language models.
- Add more static analysis rules.
- Introduce structured AI findings.
- Improve finding validation.
- Add cross-file dependency analysis.
- Add unit-test generation.
- Add automated code-fix suggestions.
- Add CI/CD integration.
- Support additional programming languages.
- Introduce human approval before applying suggested fixes.

## 12. Learning Objective

The main objective of this project is to understand how multiple AI agents can collaborate on a real software engineering task.

Instead of relying on one AI agent to perform every task, responsibilities are divided among specialist agents and coordinated by a manager.

The project provides a foundation for experimenting with agent orchestration, asynchronous execution, local language models, and practical multi-agent application development.