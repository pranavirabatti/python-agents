
import os
from datetime import datetime


def format_ai_findings(title, findings):

    section = [f"\n## {title}\n"]

    if not findings:
        section.append("No results received.\n")
        return "\n".join(section)

    for finding in findings:

        section.append(
            f"\n### File: {finding.get('file', 'Unknown')}\n"
        )

        section.append(
            finding.get("analysis", "No analysis available.")
        )

    return "\n".join(section)


def format_structured_findings(title, findings):

    section = [f"\n## {title}\n"]

    if not findings:
        section.append("No findings detected.\n")
        return "\n".join(section)

    for index, finding in enumerate(findings, start=1):

        # Support both Pydantic objects and dictionaries.
        if hasattr(finding, "model_dump"):
            finding = finding.model_dump()

        section.append(f"\n### Finding {index}: {finding.get('problem', 'Unknown issue')}\n")

        section.append(f"- **Agent:** {finding.get('agent', 'Unknown')}")
        section.append(f"- **Category:** {finding.get('category', 'Unknown')}")
        section.append(f"- **Severity:** {finding.get('severity', 'Unknown').upper()}")
        section.append(f"- **Status:** {finding.get('status', 'Unknown').upper()}")
        section.append(f"- **File:** {finding.get('file', 'Unknown')}")
        section.append(f"- **Line:** {finding.get('line', 'Unknown')}")
        section.append(f"- **Confidence:** {finding.get('confidence', 'Unknown')}")

        section.append(
            f"- **Evidence:** `{finding.get('evidence', 'Not provided')}`"
        )

        section.append(
            f"- **Explanation:** {finding.get('explanation', 'Not provided')}"
        )

        section.append(
            f"- **Suggested Fix:** {finding.get('suggested_fix', 'Not provided')}"
        )

    return "\n".join(section)


def generate_report(
    project_path,
    ai_findings,
    static_findings,
    security_results=None,
    architecture_findings=None
):

    reports_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "reports"
    )

    os.makedirs(reports_dir, exist_ok=True)

    report_path = os.path.join(
        reports_dir,
        "code_review_report.md"
    )

    security_results = security_results or {
        "ai_findings": [],
        "static_findings": []
    }

    architecture_findings = architecture_findings or []

    security_ai_findings = security_results.get("ai_findings", [])
    security_static_findings = security_results.get("static_findings", [])

    content = []

    content.append("# Repository Code Review Report\n")

    content.append(
        f"**Project:** {os.path.basename(project_path)}"
    )

    content.append(
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    )

    # Executive Summary
    content.append("## 1. Executive Summary\n")

    content.append(f"- Code Review AI records: {len(ai_findings)}")
    content.append(f"- Security AI records: {len(security_ai_findings)}")
    content.append(f"- Security static findings: {len(security_static_findings)}")
    content.append(f"- Architecture AI records: {len(architecture_findings)}")
    content.append(f"- General static findings: {len(static_findings)}")

    content.append(
        "\n**Important:** AI records are analysis responses, not necessarily "
        "confirmed vulnerabilities or unique defects. Static findings represent "
        "detected code patterns and may also require manual verification.\n"
    )

    # Code Review
    content.append(
        format_ai_findings("2. Code Review Findings", ai_findings)
    )

    # Security AI
    content.append(
        format_ai_findings("3. Security AI Review", security_ai_findings)
    )

    # Security Static
    content.append(
        format_structured_findings(
            "4. Security Static Analysis",
            security_static_findings
        )
    )

    # Architecture
    content.append(
        format_ai_findings(
            "5. Architecture Review",
            architecture_findings
        )
    )

    # General Static Analysis
    content.append(
        format_structured_findings(
            "6. General Static Analysis",
            static_findings
        )
    )

    # Limitations
    content.append("\n## 7. Review Limitations\n")

    content.append(
        "- AI findings are free-text observations and have not been "
        "independently validated."
    )
    content.append(
        "- Structured static findings are deduplicated using file, line, "
        "category, and problem."
    )
    content.append(
        "- Semantically similar AI findings may still appear more than once."
    )
    content.append(
        "- Static analysis detects only the patterns implemented in its rules."
    )
    content.append(
        "- The analyzers do not perform complete cross-file data-flow analysis."
    )
    content.append(
        "- Architecture review currently analyses individual files, "
        "not the complete dependency graph."
    )
    content.append(
        "- Confidence scores are heuristic values, not calibrated probabilities."
    )
    content.append(
        "- The small local language model may produce incomplete, "
        "contradictory, or incorrect observations."
    )

    with open(report_path, "w", encoding="utf-8") as file:
        file.write("\n".join(content))

    print("\n========== REPORT GENERATED ==========")
    print("Report location:", report_path)

    return report_path
