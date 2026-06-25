"""Module 7 – Gap Analysis."""

import streamlit as st

from core.controls_data import TARGET_STATE
from core.scoring import calculate_domain_scores
from config.settings import DANGER, SUCCESS, WARNING


def render(controls_df):
    st.markdown('<p class="header-title">Gap Analysis</p>', unsafe_allow_html=True)
    st.caption("Compare current state vs target state and identify remediation priorities")

    current_scores = calculate_domain_scores(controls_df)
    target = TARGET_STATE

    st.subheader("Current vs Target State")
    gaps = []
    for domain in target:
        current = current_scores.get(domain, 0)
        tgt = target[domain]
        gap = tgt - current
        gaps.append({"Domain": domain, "Current": current, "Target": tgt, "Gap": gap})

    import pandas as pd
    gap_df = pd.DataFrame(gaps)

    for _, row in gap_df.iterrows():
        c1, c2, c3 = st.columns([2, 1, 1])
        with c1:
            st.markdown(f"**{row['Domain']}**")
            st.progress(min(row["Current"] / 100, 1.0))
        with c2:
            st.metric("Current", f"{row['Current']}%")
        with c3:
            st.metric("Gap", f"{row['Gap']}%", delta=f"-{row['Gap']}%", delta_color="inverse")

    high_gaps = gap_df[gap_df["Gap"] > 50]
    med_gaps = gap_df[(gap_df["Gap"] > 25) & (gap_df["Gap"] <= 50)]
    low_gaps = gap_df[gap_df["Gap"] <= 25]

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="kpi-card"><div class="kpi-value" style="color:{DANGER};">{len(high_gaps)}</div><div class="kpi-label">High Priority Gaps</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="kpi-card"><div class="kpi-value" style="color:{WARNING};">{len(med_gaps)}</div><div class="kpi-label">Medium Priority Gaps</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="kpi-card"><div class="kpi-value" style="color:{SUCCESS};">{len(low_gaps)}</div><div class="kpi-label">Low Priority Gaps</div></div>', unsafe_allow_html=True)

    st.subheader("Missing / Failing Controls")
    failing = controls_df[controls_df["Status"].isin(["Non-Compliant", "Partial"])]
    st.dataframe(failing[["Control ID", "Control Name", "Category", "Status", "Risk", "Owner"]], use_container_width=True, hide_index=True)

    st.subheader("Recommendations")
    recommendations = {
        "High Priority": "Address all Non-Compliant controls in Election Systems and Access Management domains immediately. These pose direct threats to election integrity.",
        "Medium Priority": "Remediate Partial controls in Infrastructure Security and Monitoring. Schedule remediation within 30 days.",
        "Low Priority": "Complete documentation and evidence collection for Compliant controls. Schedule annual reviews.",
    }
    for priority, rec in recommendations.items():
        with st.expander(priority):
            st.markdown(rec)
