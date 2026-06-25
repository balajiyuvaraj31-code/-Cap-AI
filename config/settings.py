"""CAP AI – Election Cybersecurity Posture Monitor – Configuration."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
DATA_DIR = BASE_DIR / "data"
LOGO_PATH = ASSETS_DIR / "cap_ai_logo.svg"

# Brand colors
PRIMARY = "#1E3A8A"
SECONDARY = "#38BDF8"
SUCCESS = "#10B981"
WARNING = "#F59E0B"
DANGER = "#EF4444"

STATUS_OPTIONS = ["Compliant", "Partial", "Non-Compliant"]
RISK_LEVELS = ["Low", "Medium", "High", "Critical"]
STATUS_SCORES = {"Compliant": 100, "Partial": 50, "Non-Compliant": 0}

MATURITY_LEVELS = [
    (0, 20, "Initial"),
    (21, 40, "Developing"),
    (41, 60, "Defined"),
    (61, 80, "Managed"),
    (81, 100, "Optimized"),
]

ROLES = ["Admin", "Auditor", "Election Officer", "Security Analyst"]

FRAMEWORKS = {
    "Election Cybersecurity Monitor": "cisa_election",
    "Banking Cybersecurity Audit": "banking",
    "ISO 27001 Assessment": "iso27001",
    "NIST CSF Assessment": "nist_csf",
    "CISA Compliance Monitoring": "cisa",
    "RBI Cyber Audit": "rbi",
    "SOC 2 Readiness": "soc2",
    "Third Party Risk Assessment": "tpra",
    "Vulnerability Management": "vuln_mgmt",
    "AI Compliance Copilot": "ai_copilot",
}

DEFAULT_USERS = {
    "admin": {"password": "admin123", "role": "Admin", "name": "System Administrator"},
    "auditor": {"password": "audit123", "role": "Auditor", "name": "Lead Auditor"},
    "officer": {"password": "elect123", "role": "Election Officer", "name": "Election Officer"},
    "analyst": {"password": "sec123", "role": "Security Analyst", "name": "Security Analyst"},
}

IMPORT_COLUMNS = [
    "Control ID", "Control Name", "Category", "Status", "Risk", "Owner", "Comments"
]

RISK_REGISTER_COLUMNS = [
    "Risk ID", "Risk Description", "Likelihood", "Impact",
    "Risk Score", "Mitigation", "Owner", "Target Date", "Status",
]
