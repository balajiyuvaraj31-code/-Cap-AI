"""Module 10 – Admin Panel."""

import streamlit as st
import pandas as pd

from config.settings import ROLES
from core.auth import has_permission, log_audit


def render():
    st.markdown('<p class="header-title">Admin Panel</p>', unsafe_allow_html=True)

    if not has_permission(["Admin"]):
        st.warning("Access restricted to Admin role. Contact your administrator.")
        return

    tab1, tab2, tab3, tab4 = st.tabs(["Users", "Roles", "Assessments", "Audit Logs"])

    with tab1:
        st.subheader("User Management")
        users = st.session_state.users_db
        user_data = [{"Username": u, "Name": d["name"], "Role": d["role"]} for u, d in users.items()]
        st.dataframe(pd.DataFrame(user_data), use_container_width=True, hide_index=True)

        with st.form("add_user"):
            st.markdown("**Add New User**")
            c1, c2 = st.columns(2)
            with c1:
                new_user = st.text_input("Username")
                new_name = st.text_input("Full Name")
            with c2:
                new_pass = st.text_input("Password", type="password")
                new_role = st.selectbox("Role", ROLES)
            if st.form_submit_button("Create User", type="primary"):
                if new_user and new_pass:
                    import hashlib
                    st.session_state.users_db[new_user] = {
                        "name": new_name or new_user,
                        "role": new_role,
                        "password_hash": hashlib.sha256(new_pass.encode()).hexdigest(),
                    }
                    log_audit("User Created", new_user)
                    st.toast(f"User {new_user} created!", icon="✅")
                    st.rerun()

    with tab2:
        st.subheader("Role Permissions")
        role_matrix = pd.DataFrame({
            "Role": ROLES,
            "Dashboard": ["✓"] * 4,
            "Checklist Edit": ["✓", "✓", "✓", "✓"],
            "Risk Register": ["✓"] * 4,
            "Reports": ["✓"] * 4,
            "Admin Panel": ["✓", "—", "—", "—"],
            "Live Monitoring": ["✓"] * 4,
        })
        st.dataframe(role_matrix, use_container_width=True, hide_index=True)

    with tab3:
        st.subheader("Assessment Management")
        assessments = st.session_state.get("assessments", [])
        st.dataframe(pd.DataFrame(assessments), use_container_width=True, hide_index=True)
        with st.form("new_assessment"):
            name = st.text_input("Assessment Name")
            if st.form_submit_button("Create Assessment"):
                new_id = f"ASM-{len(assessments) + 1:03d}"
                assessments.append({"id": new_id, "name": name, "status": "Draft", "created": pd.Timestamp.now().strftime("%Y-%m-%d")})
                st.session_state.assessments = assessments
                log_audit("Assessment Created", new_id)
                st.rerun()

    with tab4:
        st.subheader("Audit Logs")
        logs = st.session_state.get("audit_logs", [])
        if logs:
            st.dataframe(pd.DataFrame(logs), use_container_width=True, hide_index=True)
        else:
            st.info("No audit logs yet.")
