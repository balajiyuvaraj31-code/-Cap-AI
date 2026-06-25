"""Module 1 – Executive Dashboard."""

import streamlit as st

from core.scoring import calculate_domain_scores, get_kpi_summary
from utils.charts import (
    compliance_gauge,
    department_compliance,
    infrastructure_risk_matrix,
    radar_chart,
    risk_heatmap,
    trend_chart,
)
from utils.styling import kpi_card
from config.settings import DANGER, PRIMARY, SECONDARY, SUCCESS, WARNING


def render(controls_df):
    st.markdown('<p class="header-title">Executive Dashboard</p>', unsafe_allow_html=True)
    st.caption("Real-time election cybersecurity posture overview")

    kpi = get_kpi_summary(controls_df)
    domain_scores = calculate_domain_scores(controls_df)

    cols = st.columns(4)
    with cols[0]:
        st.markdown(kpi_card("Total Controls", kpi["total_controls"], color=PRIMARY), unsafe_allow_html=True)
    with cols[1]:
        st.markdown(kpi_card("Compliant", kpi["compliant"], f"+{kpi['compliance_pct']}%", SUCCESS), unsafe_allow_html=True)
    with cols[2]:
        st.markdown(kpi_card("Non-Compliant", kpi["non_compliant"], color=DANGER), unsafe_allow_html=True)
    with cols[3]:
        st.markdown(kpi_card("Security Score", f"{kpi['security_score']}%", kpi["maturity"], SECONDARY), unsafe_allow_html=True)

    cols2 = st.columns(4)
    with cols2[0]:
        st.markdown(kpi_card("High Risks", kpi["high_risks"], color=DANGER), unsafe_allow_html=True)
    with cols2[1]:
        st.markdown(kpi_card("Medium Risks", kpi["medium_risks"], color=WARNING), unsafe_allow_html=True)
    with cols2[2]:
        st.markdown(kpi_card("Low Risks", kpi["low_risks"], color=SUCCESS), unsafe_allow_html=True)
    with cols2[3]:
        st.markdown(kpi_card("Compliance %", f"{kpi['compliance_pct']}%", color=PRIMARY), unsafe_allow_html=True)

    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(compliance_gauge(kpi["security_score"]), use_container_width=True)
        st.plotly_chart(radar_chart(domain_scores), use_container_width=True)
    with c2:
        st.plotly_chart(risk_heatmap(controls_df), use_container_width=True)
        st.plotly_chart(trend_chart(), use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.plotly_chart(department_compliance(domain_scores), use_container_width=True)
    with c4:
        st.plotly_chart(infrastructure_risk_matrix(controls_df), use_container_width=True)

    st.markdown(
        f'<div class="glass-panel"><span class="maturity-badge">Maturity: {kpi["maturity"]}</span> '
        f'&nbsp; Organization is at the <strong>{kpi["maturity"]}</strong> maturity level with an overall '
        f'security score of <strong>{kpi["security_score"]}%</strong>.</div>',
        unsafe_allow_html=True,
    )
