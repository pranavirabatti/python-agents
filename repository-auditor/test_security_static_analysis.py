
import json

from security_static_analysis import find_security_issues

PROJECT_PATH = "../sample-project"

findings = find_security_issues(PROJECT_PATH)

print("\n========== STRUCTURED SECURITY FINDINGS ==========")

for finding in findings:
    print(json.dumps(
        finding.model_dump(),
        indent=4
    ))
