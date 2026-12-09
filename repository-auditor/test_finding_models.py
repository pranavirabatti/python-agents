
from finding_models import Finding, AgentResult


finding = Finding(
    agent="Security Agent",
    category="security",
    severity="high",
    status="confirmed",
    file="app.py",
    line=19,
    problem="Unsafe use of eval()",
    evidence="return eval(user_input)",
    explanation="Untrusted input may lead to arbitrary code execution.",
    suggested_fix="Use a safe expression parser.",
    confidence=0.95
)

result = AgentResult(
    agent_name="Security Agent",
    status="success",
    findings=[finding]
)

print("\n========== PYDANTIC VALIDATION ==========")

print(result.model_dump_json(indent=4))
