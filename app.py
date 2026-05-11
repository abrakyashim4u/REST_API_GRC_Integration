import requests
import csv

print("Connecting to Security Findings API...")

# Fake API endpoint for demo purposes
url = "https://jsonplaceholder.typicode.com/todos"

response = requests.get(url)

# Convert API response into JSON
data = response.json()

print("API connection successful.")
print("Processing compliance findings...")


# Function to assign risk levels
def assign_risk(finding_id):
    if finding_id <= 50:
        return "Critical"
    elif finding_id <= 120:
        return "High"
    elif finding_id <= 170:
        return "Medium"
    else:
        return "Low"


# Function to assign remediation owners
def assign_owner(risk_level):
    if risk_level == "Critical":
        return "Security Operations"
    elif risk_level == "High":
        return "Governance Risk Compliance"
    elif risk_level == "Medium":
        return "IT Operations"
    else:
        return "Business Operations"


processed_findings = []

# Process API data
for item in data:
    finding_id = item["id"]

    sample_findings = [
        "Multi-factor authentication not enforced for privileged accounts",
        "Vendor security review overdue",
        "Critical vulnerability remediation past SLA",
        "Access review not completed for terminated users",
        "Sensitive data classification missing",
        "Third-party risk assessment incomplete",
        "Weak password policy detected",
        "Security awareness training overdue",
        "Unencrypted sensitive data identified",
        "Missing audit logging configuration"
    ]

    finding_description = sample_findings[
        finding_id % len(sample_findings)
    ]

    remediated = item["completed"]

    risk_level = assign_risk(finding_id)
    assigned_owner = assign_owner(risk_level)

    processed_findings.append({
        "Finding_ID": finding_id,
        "Finding_Description": finding_description,
        "Remediated": remediated,
        "Risk_Level": risk_level,
        "Assigned_Owner": assigned_owner
    })


# Export findings to CSV
with open(
    "processed_findings.csv",
    "w",
    newline="",
    encoding="utf-8"
) as csvfile:

    fieldnames = [
        "Finding_ID",
        "Finding_Description",
        "Remediated",
        "Risk_Level",
        "Assigned_Owner"
    ]

    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()

    for finding in processed_findings:
        writer.writerow(finding)


# Governance summary calculations
total_findings = len(processed_findings)

critical_findings = 0
high_findings = 0

for finding in processed_findings:

    if finding["Risk_Level"] == "Critical":
        critical_findings += 1

    elif finding["Risk_Level"] == "High":
        high_findings += 1


summary = f"""
GRC GOVERNANCE SUMMARY
----------------------

Total Findings: {total_findings}

Critical Findings: {critical_findings}
High Findings: {high_findings}

API Integration Status: SUCCESS
Governance Review Status: COMPLETED
"""

print("\n")
print(summary)

# Export governance summary
with open(
    "governance_summary.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(summary)

print("Processed findings exported successfully.")
print("Governance summary created.")