"""AI-powered recommendation engine (rule-based)."""

RECOMMENDATIONS = {
    "Governance": {
        "risk": "Governance gaps expose election infrastructure to unmanaged security risks and audit failures.",
        "fix": "Establish board-approved security policies, document election security plans, and conduct annual reviews aligned with CISA guidelines.",
        "effort": "4-6 weeks",
        "impact": "High – foundational for all compliance frameworks",
    },
    "Access Management": {
        "risk": "Weak access controls enable unauthorized access to election systems and privileged accounts.",
        "fix": "Deploy MFA across all accounts, implement PAM solution, enforce password complexity, and schedule quarterly access reviews.",
        "effort": "2-4 weeks",
        "impact": "Critical – prevents unauthorized election system access",
    },
    "Infrastructure Security": {
        "risk": "Network vulnerabilities allow lateral movement and compromise of election infrastructure.",
        "fix": "Deploy next-gen firewalls, implement micro-segmentation, enable IDS/IPS, and harden configurations per CIS benchmarks.",
        "effort": "6-8 weeks",
        "impact": "High – protects core election network perimeter",
    },
    "Endpoint Security": {
        "risk": "Unprotected endpoints are primary attack vectors for ransomware and data exfiltration.",
        "fix": "Deploy EDR on all election workstations, automate patch management, and enforce full-disk encryption.",
        "effort": "3-5 weeks",
        "impact": "High – secures voter registration and EMS workstations",
    },
    "Election Systems": {
        "risk": "Compromised voting systems directly threaten election integrity and public trust.",
        "fix": "Air-gap critical election systems, implement tamper-evident seals, conduct pre-election security testing, and maintain chain of custody.",
        "effort": "8-12 weeks",
        "impact": "Critical – directly impacts election integrity",
    },
    "Cloud Security": {
        "risk": "Misconfigured cloud resources expose election data to unauthorized access.",
        "fix": "Implement cloud IAM least-privilege, enable encryption at rest/transit, configure centralized logging, and deploy CSPM tools.",
        "effort": "4-6 weeks",
        "impact": "High – protects cloud-hosted election data",
    },
    "Monitoring": {
        "risk": "Without continuous monitoring, threats go undetected until significant damage occurs.",
        "fix": "Deploy SIEM with election-specific use cases, centralize log collection, implement 24/7 SOC monitoring, and tune alert thresholds.",
        "effort": "6-10 weeks",
        "impact": "Critical – enables real-time threat detection",
    },
}

STATUS_PRIORITY = {"Non-Compliant": "Critical", "Partial": "High", "Compliant": "Low"}


def get_recommendation(control: dict) -> dict:
    category = control.get("Category", "Governance")
    base = RECOMMENDATIONS.get(category, RECOMMENDATIONS["Governance"])
    status = control.get("Status", "Non-Compliant")
    if status == "Compliant":
        return {
            "control_id": control.get("Control ID", ""),
            "control_name": control.get("Control Name", ""),
            "status": status,
            "priority": "Low",
            "risk_explanation": f"{control.get('Control Name', 'Control')} is fully compliant. Maintain current controls and schedule periodic reviews.",
            "recommended_fix": "Continue monitoring and document evidence for audit trail.",
            "estimated_effort": "Ongoing",
            "compliance_impact": "Maintains current compliance posture",
        }
    priority = STATUS_PRIORITY.get(status, "High")
    risk_level = control.get("Risk", "Medium")
    if risk_level in ("High", "Critical") and status == "Non-Compliant":
        priority = "Critical"
    return {
        "control_id": control.get("Control ID", ""),
        "control_name": control.get("Control Name", ""),
        "status": status,
        "priority": priority,
        "risk_explanation": f"{control.get('Control Name', 'Control')} is {status.lower()} with {risk_level} risk. {base['risk']}",
        "recommended_fix": base["fix"],
        "estimated_effort": base["effort"],
        "compliance_impact": base["impact"],
    }


def get_failed_recommendations(controls_df):
    failed = controls_df[controls_df["Status"].isin(["Non-Compliant", "Partial"])]
    return [get_recommendation(row.to_dict()) for _, row in failed.iterrows()]
