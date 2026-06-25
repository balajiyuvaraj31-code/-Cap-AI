"""Module 2 – CISA Election Security Checklist."""

from datetime import date

import streamlit as st

from config.settings import RISK_LEVELS, STATUS_OPTIONS
from core.auth import log_audit
from core.data_store import get_controls, update_controls


def render():
    st.markdown('<p class="header-title">CISA Election Security Checklist</p>', unsafe_allow_html=True)
    st.caption("Assess controls against CISA Election Security Guidelines")

    controls_df = get_controls()
    categories = controls_df["Category"].unique().tolist()
    selected_cat = st.selectbox("Filter by Category", ["All Categories"] + categories)

    filtered = controls_df if selected_cat == "All Categories" else controls_df[controls_df["Category"] == selected_cat]

    st.metric("Controls in View", len(filtered))
    progress = (filtered["Status"] == "Compliant").sum() / max(len(filtered), 1)
    st.progress(progress, text=f"Category Compliance: {progress * 100:.0f}%")

    for idx, row in filtered.iterrows():
        status_class = row["Status"].lower().replace("-", "-")
        with st.expander(f"[{row['Control ID']}] {row['Control Name']} — {row['Status']}", expanded=False):
            c1, c2, c3 = st.columns(3)
            with c1:
                new_status = st.selectbox(
                    "Status", STATUS_OPTIONS,
                    index=STATUS_OPTIONS.index(row["Status"]) if row["Status"] in STATUS_OPTIONS else 0,
                    key=f"status_{idx}",
                )
            with c2:
                new_risk = st.selectbox(
                    "Risk Level", RISK_LEVELS,
                    index=RISK_LEVELS.index(row["Risk"]) if row["Risk"] in RISK_LEVELS else 1,
                    key=f"risk_{idx}",
                )
            with c3:
                new_owner = st.text_input("Owner", value=row["Owner"], key=f"owner_{idx}")

            due_val = row.get("Due Date", "")
            try:
                due_default = date.fromisoformat(str(due_val)) if due_val else date.today()
            except ValueError:
                due_default = date.today()
            new_due = st.date_input("Due Date", value=due_default, key=f"due_{idx}")
            new_comments = st.text_area("Comments", value=row.get("Comments", ""), key=f"comments_{idx}")
            evidence = st.file_uploader("Evidence Upload", key=f"evidence_{idx}", type=["pdf", "png", "jpg", "docx", "xlsx"])

            if st.button("Save Control", key=f"save_{idx}"):
                controls_df.at[idx, "Status"] = new_status
                controls_df.at[idx, "Risk"] = new_risk
                controls_df.at[idx, "Owner"] = new_owner
                if new_due:
                    controls_df.at[idx, "Due Date"] = new_due.isoformat()
                controls_df.at[idx, "Comments"] = new_comments
                if evidence:
                    controls_df.at[idx, "Evidence"] = evidence.name
                update_controls(controls_df)
                log_audit("Control Updated", f"{row['Control ID']} set to {new_status}")
                st.toast(f"Control {row['Control ID']} updated!", icon="✅")
                st.rerun()

    st.markdown("---")
    st.subheader("Controls Overview")
    st.dataframe(filtered, use_container_width=True, hide_index=True)
