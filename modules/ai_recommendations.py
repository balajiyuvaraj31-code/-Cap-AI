"""Module 8 – AI Recommendation Engine."""

import streamlit as st

from core.ai_recommendations import get_failed_recommendations
from config.settings import DANGER, SUCCESS, WARNING, PRIMARY


PRIORITY_COLORS = {"Critical": DANGER, "High": WARNING, "Low": SUCCESS}


def render(controls_df):
    st.markdown('<p class="header-title">AI Recommendation Engine</p>', unsafe_allow_html=True)
    st.caption("Intelligent remediation guidance for failed and partial controls")

    recs = get_failed_recommendations(controls_df)
    if not recs:
        st.success("All controls are compliant! No recommendations needed.")
        return

    c1, c2, c3 = st.columns(3)
    critical = sum(1 for r in recs if r["priority"] == "Critical")
    high = sum(1 for r in recs if r["priority"] == "High")
    with c1:
        st.metric("Total Recommendations", len(recs))
    with c2:
        st.metric("Critical Priority", critical)
    with c3:
        st.metric("High Priority", high)

    filter_priority = st.multiselect("Filter by Priority", ["Critical", "High", "Low"], default=["Critical", "High", "Low"])

    for rec in recs:
        if rec["priority"] not in filter_priority:
            continue
        color = PRIORITY_COLORS.get(rec["priority"], PRIMARY)
        with st.expander(f"[{rec['priority']}] {rec['control_id']} – {rec['control_name']}", expanded=rec["priority"] == "Critical"):
            st.markdown(
                f'<div class="rec-card">'
                f'<p><strong style="color:{color};">Priority:</strong> {rec["priority"]} &nbsp;|&nbsp; '
                f'<strong>Status:</strong> {rec["status"]}</p>'
                f'<p><strong>Risk Explanation:</strong> {rec["risk_explanation"]}</p>'
                f'<p><strong>Recommended Fix:</strong> {rec["recommended_fix"]}</p>'
                f'<p><strong>Estimated Effort:</strong> {rec["estimated_effort"]} &nbsp;|&nbsp; '
                f'<strong>Compliance Impact:</strong> {rec["compliance_impact"]}</p>'
                f'</div>',
                unsafe_allow_html=True,
            )
