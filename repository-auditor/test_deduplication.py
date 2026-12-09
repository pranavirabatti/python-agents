
from finding_models import Finding
from manager import deduplicate_findings


finding_one = Finding(
    agent="Security Agent",
    category="security",
    severity="medium",
    status="potential",
    file="app.py",
    line=19,
    problem="Unsafe use of eval()",
    evidence="eval(user_input)",
    explanation="Dynamic code execution may be unsafe.",
    suggested_fix="Avoid eval().",
    confidence=0.80
)

finding_two = Finding(
    agent="Security Static Analyzer",
    category="security",
    severity="high",
    status="potential",
    file="app.py",
    line=19,
    problem="Unsafe use of eval()",
    evidence="eval(user_input)",
    explanation="Executing dynamic expressions may lead to code execution.",
    suggested_fix="Use a safe alternative.",
    confidence=0.95
)

results = deduplicate_findings([finding_one, finding_two])

print("\n========== DEDUPLICATION TEST ==========")
print("Input findings:", 2)
print("Output findings:", len(results))

for finding in results:
    print(finding.model_dump_json(indent=4))
