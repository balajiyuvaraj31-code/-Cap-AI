"""Bonus – Election Cyber Resilience Index."""

import streamlit as st

from core.scoring import calculate_overall_score, calculate_compliance_pct, count_by_risk
from utils.charts import compliance_gauge, resilience_dashboard, trend_chart
from utils.styling import kpi_card
from config.settings import PRIMARY, SECONDARY, SUCCESS, WARNING, DANGER


def render(controls_df):
    st.markdown('<p class="header-title">Election Cyber Resilience Index</p>', unsafe_allow_html=True)
    st.caption("Executive-grade cyber resilience metrics — Microsoft Defender & Splunk ES inspired")

    overall = calculate_overall_score(controls_df)
    compliance = calculate_compliance_pct(controls_df)
    risks = count_by_risk(controls_df)
    total_risk = sum(risks.values()) or 1
    high_risk_pct = (risks.get("High", 0) + risks.get("Critical", 0)) / total_risk * 100

    readiness = round((overall + compliance) / 2, 1)
    resilience = round(overall * 0.6 + compliance * 0.4, 1)
    attack_surface = round(100 - high_risk_pct, 1)
    threat_exposure = round(high_risk_pct * 1.2, 1)

    scores = {
        "Readiness Score": readiness,
        "Cyber Resilience": resilience,
        "Compliance Trend": compliance,
        "Attack Surface Rating": attack_surface,
        "Threat Exposure Index": max(0, 100 - threat_exposure),
    }

    cols = st.columns(5)
    colors = [PRIMARY, SECONDARY, SUCCESS, WARNING, DANGER]
    for col, (label, val), color in zip(cols, scores.items(), colors):
        with col:
            st.markdown(kpi_card(label, f"{val}%", color=color), unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(compliance_gauge(readiness, "Overall Readiness Score"), use_container_width=True)
        st.plotly_chart(resilience_dashboard(scores), use_container_width=True)
    with c2:
        st.plotly_chart(compliance_gauge(resilience, "Cyber Resilience Score"), use_container_width=True)
        st.plotly_chart(trend_chart(), use_container_width=True)

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.subheader("Resilience Assessment")
    assessments = [
        ("Election Infrastructure Protection", readiness, "Voting systems, EMS, and poll books security posture"),
        ("Identity & Access Resilience", round(overall * 0.9, 1), "MFA, PAM, and access review maturity"),
        ("Threat Detection Capability", round(compliance * 0.85, 1), "SIEM, EDR, and monitoring coverage"),
        ("Incident Response Readiness", round((overall + attack_surface) / 2, 1), "IR plans, DR testing, and playbooks"),
        ("Supply Chain Security", round(attack_surface * 0.8, 1), "Third-party vendor and supply chain risk"),
    ]
    for name, score, desc in assessments:
        color = SUCCESS if score >= 80 else WARNING if score >= 50 else DANGER
        st.markdown(f"**{name}** — {score}%")
        st.progress(score / 100)
        st.caption(desc)
    st.markdown('</div>', unsafe_allow_html=True)
