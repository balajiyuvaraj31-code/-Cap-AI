"""Module 5 – Risk Register."""

import streamlit as st
import pandas as pd

from core.data_store import get_risks, update_risks
from core.auth import log_audit
from utils.charts import risk_register_heatmap
from config.settings import RISK_LEVELS


def render():
    st.markdown('<p class="header-title">Risk Register</p>', unsafe_allow_html=True)
    st.caption("Track, filter, and visualize organizational cyber risks")

    risks_df = get_risks()

    c1, c2, c3 = st.columns(3)
    with c1:
        search = st.text_input("Search", placeholder="Search risks...")
    with c2:
        status_filter = st.multiselect("Status", risks_df["Status"].unique().tolist(), default=risks_df["Status"].unique().tolist())
    with c3:
        risk_filter = st.multiselect("Likelihood", risks_df["Likelihood"].unique().tolist(), default=risks_df["Likelihood"].unique().tolist())

    filtered = risks_df[
        risks_df["Status"].isin(status_filter) & risks_df["Likelihood"].isin(risk_filter)
    ]
    if search:
        filtered = filtered[filtered["Risk Description"].str.contains(search, case=False, na=False)]

    st.plotly_chart(risk_register_heatmap(filtered), use_container_width=True)

    st.dataframe(filtered, use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)
    with col1:
        csv = filtered.to_csv(index=False).encode("utf-8")
        st.download_button("Export CSV", csv, "risk_register.csv", "text/csv", use_container_width=True)
    with col2:
        buf = __import__("io").BytesIO()
        filtered.to_excel(buf, index=False, engine="openpyxl")
        st.download_button("Export Excel", buf.getvalue(), "risk_register.xlsx",
                           "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)

    st.markdown("---")
    st.subheader("Add New Risk")
    with st.form("add_risk"):
        desc = st.text_input("Risk Description")
        c1, c2 = st.columns(2)
        with c1:
            likelihood = st.selectbox("Likelihood", RISK_LEVELS)
            impact = st.selectbox("Impact", RISK_LEVELS)
        with c2:
            owner = st.text_input("Owner")
            target = st.date_input("Target Date")
        mitigation = st.text_area("Mitigation")
        if st.form_submit_button("Add Risk", type="primary"):
            lik_map = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}
            score = lik_map.get(likelihood, 2) * lik_map.get(impact, 2)
            new_id = f"RISK-{len(risks_df) + 1:03d}"
            new_row = pd.DataFrame([{
                "Risk ID": new_id, "Risk Description": desc,
                "Likelihood": likelihood, "Impact": impact, "Risk Score": score,
                "Mitigation": mitigation, "Owner": owner,
                "Target Date": target.isoformat(), "Status": "Open",
            }])
            update_risks(pd.concat([risks_df, new_row], ignore_index=True))
            log_audit("Risk Added", new_id)
            st.toast(f"Risk {new_id} added!", icon="✅")
            st.rerun()
