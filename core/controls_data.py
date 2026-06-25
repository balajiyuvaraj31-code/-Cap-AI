"""CISA Election Security Checklist – default control definitions."""

from datetime import date, timedelta

CATEGORIES = {
    "Governance": [
        "Security Policies",
        "Election Security Plan",
        "Incident Response Plan",
        "Disaster Recovery",
    ],
    "Access Management": [
        "MFA Enabled",
        "Privileged Access Control",
        "Password Policy",
        "Account Reviews",
    ],
    "Infrastructure Security": [
        "Firewall Monitoring",
        "Network Segmentation",
        "IDS/IPS",
        "Secure Configurations",
    ],
    "Endpoint Security": [
        "Antivirus",
        "EDR",
        "Patch Management",
        "Device Encryption",
    ],
    "Election Systems": [
        "Voting Machine Security",
        "Ballot Scanner Security",
        "Poll Book Security",
        "Election Management Systems",
    ],
    "Cloud Security": [
        "Backup Protection",
        "IAM Controls",
        "Logging",
        "Cloud Monitoring",
    ],
    "Monitoring": [
        "SIEM",
        "Log Collection",
        "Threat Detection",
        "Security Alerts",
    ],
}

DEFAULT_STATUSES = ["Partial", "Compliant", "Non-Compliant", "Partial"]
DEFAULT_RISKS = ["Medium", "Low", "High", "Medium", "Low", "High", "Critical"]
DEFAULT_OWNERS = [
    "CISO Office", "Election Director", "IT Security", "Infrastructure Team",
    "Endpoint Team", "Election Systems", "Cloud Ops", "SOC Team",
]


def build_default_controls():
    """Build the default CISA election security control registry."""
    controls = []
    idx = 1
    base_date = date.today()
    for cat_idx, (category, items) in enumerate(CATEGORIES.items()):
        for item_idx, name in enumerate(items):
            cid = f"CISA-EL-{idx:03d}"
            status = DEFAULT_STATUSES[(idx - 1) % len(DEFAULT_STATUSES)]
            risk = DEFAULT_RISKS[(idx - 1) % len(DEFAULT_RISKS)]
            owner = DEFAULT_OWNERS[(cat_idx + item_idx) % len(DEFAULT_OWNERS)]
            due = base_date + timedelta(days=30 + (idx * 7))
            controls.append({
                "Control ID": cid,
                "Control Name": name,
                "Category": category,
                "Status": status,
                "Risk": risk,
                "Owner": owner,
                "Due Date": due.isoformat(),
                "Comments": "",
                "Evidence": "",
            })
            idx += 1
    return controls


def build_default_risks():
    """Build sample risk register entries."""
    return [
        {
            "Risk ID": "RISK-001",
            "Risk Description": "Unpatched election management system vulnerabilities",
            "Likelihood": "High",
            "Impact": "Critical",
            "Risk Score": 20,
            "Mitigation": "Implement automated patch management within 72 hours",
            "Owner": "IT Security",
            "Target Date": (date.today() + timedelta(days=14)).isoformat(),
            "Status": "Open",
        },
        {
            "Risk ID": "RISK-002",
            "Risk Description": "Insufficient MFA coverage on privileged accounts",
            "Likelihood": "Medium",
            "Impact": "High",
            "Risk Score": 12,
            "Mitigation": "Enforce MFA for all admin and election system accounts",
            "Owner": "CISO Office",
            "Target Date": (date.today() + timedelta(days=7)).isoformat(),
            "Status": "In Progress",
        },
        {
            "Risk ID": "RISK-003",
            "Risk Description": "Missing network segmentation between election and corporate networks",
            "Likelihood": "Medium",
            "Impact": "High",
            "Risk Score": 12,
            "Mitigation": "Deploy VLAN segmentation and firewall rules",
            "Owner": "Infrastructure Team",
            "Target Date": (date.today() + timedelta(days=30)).isoformat(),
            "Status": "Open",
        },
        {
            "Risk ID": "RISK-004",
            "Risk Description": "Incomplete disaster recovery testing for election systems",
            "Likelihood": "Low",
            "Impact": "Critical",
            "Risk Score": 10,
            "Mitigation": "Conduct quarterly DR drills with documented results",
            "Owner": "Election Director",
            "Target Date": (date.today() + timedelta(days=45)).isoformat(),
            "Status": "Open",
        },
        {
            "Risk ID": "RISK-005",
            "Risk Description": "SIEM alert fatigue causing missed critical events",
            "Likelihood": "High",
            "Impact": "Medium",
            "Risk Score": 9,
            "Mitigation": "Tune SIEM rules and implement alert prioritization",
            "Owner": "SOC Team",
            "Target Date": (date.today() + timedelta(days=21)).isoformat(),
            "Status": "In Progress",
        },
    ]


TARGET_STATE = {
    "Governance": 100,
    "Access Management": 100,
    "Infrastructure Security": 100,
    "Endpoint Security": 100,
    "Election Systems": 100,
    "Cloud Security": 100,
    "Monitoring": 100,
}
