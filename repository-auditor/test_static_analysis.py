
import json

from static_analysis import find_division_by_zero

PROJECT_PATH = "../sample-project"

findings = find_division_by_zero(PROJECT_PATH)

print("\n========== STRUCTURED STATIC ANALYSIS RESULTS ==========")

for finding in findings:
    print(json.dumps(finding.model_dump(), indent=4))
