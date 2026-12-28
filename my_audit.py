import csv
from datetime import date

TODAY = date(2026, 12, 27)
ADMIN_RULES = {
    "IT Administrator": ["ANY"],
    "DevOps Engineer": ["AWS", "GitHub"],
}

def load(filename):
    with open(filename, newline="") as f:
        return list(csv.DictReader(f))

employees = load("employees.csv")
accounts = load("accounts.csv")
people = {e["employee_id"]: e for e in employees}
findings = []

def report(account, problem, severity, action, days_open=""):
    findings.append({
        "account_id": account["account_id"],
        "employee_id": account["employee_id"],
        "application": account["application"],
        "problem": problem,
        "severity": severity,
        "action": action,
        "days_open": days_open,
    })

for a in accounts:
    if a["account_status"] != "active":
        continue

    e = people.get(a["employee_id"])

    if e is None:
        report(a, "No owner", "High", "Find an owner or disable")
    elif e["status"] == "leaver":
        days = (TODAY - date.fromisoformat(e["leaving_date"])).days
        report(a, "Leaver active", "Critical", "Disable now", days)
        if a["last_login"] > e["leaving_date"]:
            report(a, "Login after leaving", "Critical", "Disable and investigate", days)
        
    if a["access_level"] == "admin":
        role = e["role"] if e else "unknown"
        allowed = ADMIN_RULES.get(role, [])
        if "ANY" not in allowed and a["application"] not in allowed:
            report(a, "Unjustified admin", "High", "Reduce access")

    if a["last_login"] == "":
        report(a, "Never used", "Medium", "Confirm it is needed")
    elif (TODAY - date.fromisoformat(a["last_login"])).days >= 90:
        report(a, "Unused 90+ days", "Medium", "Confirm it is needed")

columns = ["account_id", "employee_id", "application", "problem", "severity", "action", "days_open"]
with open("findings.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    writer.writerows(findings)

print(len(findings), "findings saved to findings.csv")