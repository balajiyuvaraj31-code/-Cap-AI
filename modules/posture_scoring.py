"""Module 3 – Cybersecurity Posture Scoring."""

import streamlit as st

from core.scoring import calculate_domain_scores, calculate_overall_score, get_maturity_level
from utils.charts import compliance_gauge, radar_chart
from utils.styling import kpi_card
from config.settings import PRIMARY, SECONDARY, SUCCESS, WARNING, DANGER, STATUS_SCORES


def render(controls_df):
    st.markdown('<p class="header-title">Cybersecurity Posture Scoring</p>', unsafe_allow_html=True)
    st.caption("Domain scores, maturity assessment, and compliance breakdown")

    overall = calculate_overall_score(controls_df)
    maturity = get_maturity_level(overall)
    domain_scores = calculate_domain_scores(controls_df)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(kpi_card("Overall Score", f"{overall}%", color=PRIMARY), unsafe_allow_html=True)
    with c2:
        st.markdown(kpi_card("Maturity Level", maturity, color=SECONDARY), unsafe_allow_html=True)
    with c3:
        avg_domain = round(sum(domain_scores.values()) / max(len(domain_scores), 1), 1)
        st.markdown(kpi_card("Avg Domain Score", f"{avg_domain}%", color=SUCCESS), unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(compliance_gauge(overall, "Security Posture Score"), use_container_width=True)
    with col2:
        st.plotly_chart(radar_chart(domain_scores), use_container_width=True)

    st.subheader("Score Breakdown by Domain")
    for domain, score in domain_scores.items():
        color = SUCCESS if score >= 80 else WARNING if score >= 50 else DANGER
        st.markdown(f"**{domain}** — {score}%")
        st.progress(score / 100)
        st.markdown(f'<span style="color:{color};font-size:0.85rem;">Maturity: {get_maturity_level(score)}</span>', unsafe_allow_html=True)

    st.subheader("Scoring Methodology")
    st.markdown(
        "| Status | Score |\n|---|---|\n"
        "| Compliant | 100 |\n| Partial | 50 |\n| Non-Compliant | 0 |"
    )

    st.subheader("Maturity Levels")
    st.markdown(
        "| Score Range | Level |\n|---|---|\n"
        "| 0–20 | Initial |\n| 21–40 | Developing |\n"
        "| 41–60 | Defined |\n| 61–80 | Managed |\n| 81–100 | Optimized |"
    )

    st.markdown(
        f'<div class="glass-panel"><span class="maturity-badge">{maturity}</span> '
        f'Current organization maturity is <strong>{maturity}</strong> at <strong>{overall}%</strong> overall score.</div>',
        unsafe_allow_html=True,
    )
