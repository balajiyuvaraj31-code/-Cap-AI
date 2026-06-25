"""Cybersecurity posture scoring engine."""

import pandas as pd

from config.settings import MATURITY_LEVELS, STATUS_SCORES


def get_maturity_level(score: float) -> str:
    for low, high, label in MATURITY_LEVELS:
        if low <= score <= high:
            return label
    return "Optimized"


def calculate_domain_scores(controls_df: pd.DataFrame) -> dict:
    if controls_df.empty:
        return {}
    scores = {}
    for category, group in controls_df.groupby("Category"):
        values = group["Status"].map(STATUS_SCORES).fillna(0)
        scores[category] = round(values.mean(), 1)
    return scores


def calculate_overall_score(controls_df: pd.DataFrame) -> float:
    if controls_df.empty:
        return 0.0
    values = controls_df["Status"].map(STATUS_SCORES).fillna(0)
    return round(values.mean(), 1)


def calculate_compliance_pct(controls_df: pd.DataFrame) -> float:
    if controls_df.empty:
        return 0.0
    compliant = (controls_df["Status"] == "Compliant").sum()
    return round(compliant / len(controls_df) * 100, 1)


def count_by_status(controls_df: pd.DataFrame) -> dict:
    if controls_df.empty:
        return {"Compliant": 0, "Partial": 0, "Non-Compliant": 0}
    counts = controls_df["Status"].value_counts().to_dict()
    for s in ["Compliant", "Partial", "Non-Compliant"]:
        counts.setdefault(s, 0)
    return counts


def count_by_risk(controls_df: pd.DataFrame) -> dict:
    if controls_df.empty:
        return {"High": 0, "Medium": 0, "Low": 0, "Critical": 0}
    counts = controls_df["Risk"].value_counts().to_dict()
    for r in ["High", "Medium", "Low", "Critical"]:
        counts.setdefault(r, 0)
    return counts


def get_kpi_summary(controls_df: pd.DataFrame) -> dict:
    status_counts = count_by_status(controls_df)
    risk_counts = count_by_risk(controls_df)
    return {
        "total_controls": len(controls_df),
        "compliant": status_counts["Compliant"],
        "partial": status_counts["Partial"],
        "non_compliant": status_counts["Non-Compliant"],
        "high_risks": risk_counts.get("High", 0) + risk_counts.get("Critical", 0),
        "medium_risks": risk_counts.get("Medium", 0),
        "low_risks": risk_counts.get("Low", 0),
        "compliance_pct": calculate_compliance_pct(controls_df),
        "security_score": calculate_overall_score(controls_df),
        "maturity": get_maturity_level(calculate_overall_score(controls_df)),
    }
