
import asyncio
import re

from agents import code_analysis_agent
from security_agent import security_agent
from architecture_agent import architecture_agent

from static_analysis import find_division_by_zero
from finding_models import Finding
from report_generator import generate_report


def deduplicate_findings(findings):

    unique = {}

    severity_order = {
        "critical": 5,
        "high": 4,
        "medium": 3,
        "low": 2,
        "info": 1
    }

    status_order = {
        "confirmed": 3,
        "potential": 2,
        "recommendation": 1
    }

    for finding in findings:

        # Convert dictionaries into validated Finding objects.
        if isinstance(finding, dict):
            finding = Finding(**finding)

        key = (
            finding.file.lower().replace("\\", "/"),
            finding.line,
            finding.category,
            re.sub(r"[^a-z0-9]", "", finding.problem.lower())
        )

        if key not in unique:
            unique[key] = finding
            continue

        existing = unique[key]

        data = existing.model_dump()

        # Preserve all agents that detected this issue.
        agents = set(existing.agent.split(" + "))
        agents.update(finding.agent.split(" + "))
        data["agent"] = " + ".join(sorted(agents))

        # Preserve distinct evidence.
        if finding.evidence not in existing.evidence:
            data["evidence"] = (
                existing.evidence + " | " + finding.evidence
            )

        # Keep the highest severity and strongest status.
        if severity_order[finding.severity] > severity_order[existing.severity]:
            data["severity"] = finding.severity

        if status_order[finding.status] > status_order[existing.status]:
            data["status"] = finding.status

        data["confidence"] = max(
            existing.confidence,
            finding.confidence
        )

        unique[key] = Finding(**data)

    return list(unique.values())


async def manager_agent(project_path, skills):

    print("\n[Manager Agent] Started")
    print("\n[Manager Agent] Delegating tasks to specialist agents...")

    async def run_code_review():
        return await code_analysis_agent(
            project_path,
            skills["code"]
        )

    async def run_security_review():
        return await security_agent(
            project_path,
            skills["security"]
        )

    async def run_architecture_review():
        return await architecture_agent(
            project_path,
            skills["architecture"]
        )

    async def run_static_analysis():
        return await asyncio.to_thread(
            find_division_by_zero,
            project_path
        )

    results = await asyncio.gather(
        run_code_review(),
        run_security_review(),
        run_architecture_review(),
        run_static_analysis(),
        return_exceptions=True
    )

    ai_findings, security_results, architecture_findings, static_findings = results

    if isinstance(ai_findings, Exception):
        print("[Manager] Code Review failed:", ai_findings)
        ai_findings = []

    if isinstance(security_results, Exception):
        print("[Manager] Security Review failed:", security_results)
        security_results = {
            "ai_findings": [],
            "static_findings": []
        }

    if isinstance(architecture_findings, Exception):
        print("[Manager] Architecture Review failed:", architecture_findings)
        architecture_findings = []

    if isinstance(static_findings, Exception):
        print("[Manager] Static Analysis failed:", static_findings)
        static_findings = []

    # Combine structured findings from both static analyzers.
    all_static_findings = (
        security_results.get("static_findings", [])
        + static_findings
    )

    print("\n[Manager Agent] Normalizing and deduplicating findings...")

    all_static_findings = deduplicate_findings(all_static_findings)

    # Keep the findings in their original report categories.
    security_static_findings = [
        finding for finding in all_static_findings
        if finding.category == "security"
    ]

    general_static_findings = [
        finding for finding in all_static_findings
        if finding.category == "static_analysis"
    ]

    security_results["static_findings"] = security_static_findings

    print("\n[Manager Agent] Collecting Results...")

    print("Code Review:", len(ai_findings))
    print("Security AI:", len(security_results["ai_findings"]))
    print("Security Static:", len(security_static_findings))
    print("Architecture:", len(architecture_findings))
    print("General Static:", len(general_static_findings))
    print("Unique Structured Findings:", len(all_static_findings))

    report_path = generate_report(
        project_path=project_path,
        ai_findings=ai_findings,
        static_findings=general_static_findings,
        security_results=security_results,
        architecture_findings=architecture_findings
    )

    print("\n[Manager Agent] All tasks completed.")

    return report_path
