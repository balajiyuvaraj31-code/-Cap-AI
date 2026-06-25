"""Authentication and session management."""

import hashlib
from datetime import datetime

import streamlit as st

from config.settings import DEFAULT_USERS


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def init_session_state():
    defaults = {
        "authenticated": False,
        "user": None,
        "role": None,
        "dark_mode": False,
        "framework": "Election Cybersecurity Monitor",
        "audit_logs": [],
        "users_db": {k: {**v, "password_hash": _hash_password(v["password"])} for k, v in DEFAULT_USERS.items()},
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def log_audit(action: str, details: str = ""):
    user = st.session_state.get("user", "system")
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user": user,
        "action": action,
        "details": details,
    }
    st.session_state.audit_logs.insert(0, entry)
    if len(st.session_state.audit_logs) > 500:
        st.session_state.audit_logs = st.session_state.audit_logs[:500]


def authenticate(username: str, password: str) -> bool:
    users = st.session_state.users_db
    if username not in users:
        return False
    user = users[username]
    if user["password_hash"] != _hash_password(password):
        return False
    st.session_state.authenticated = True
    st.session_state.user = username
    st.session_state.role = user["role"]
    log_audit("Login", f"User {username} logged in as {user['role']}")
    return True


def logout():
    user = st.session_state.get("user", "unknown")
    log_audit("Logout", f"User {user} logged out")
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.role = None


def has_permission(required_roles: list) -> bool:
    return st.session_state.get("role") in required_roles


def render_login_page(logo_path):
    import streamlit as st
    from utils.styling import inject_login_css

    inject_login_css()
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image(str(logo_path), width=180)
        st.markdown(
            "<h2 style='text-align:center;color:#1E3A8A;'>CAP AI</h2>"
            "<p style='text-align:center;color:#64748B;'>Election Cybersecurity Posture Monitor</p>"
            "<p style='text-align:center;font-size:0.85rem;color:#94A3B8;'>Powered by Valetda.com</p>",
            unsafe_allow_html=True,
        )
        with st.form("login_form"):
            username = st.text_input("Username", placeholder="admin")
            password = st.text_input("Password", type="password", placeholder="••••••••")
            submitted = st.form_submit_button("Sign In", use_container_width=True, type="primary")
            if submitted:
                if authenticate(username, password):
                    st.success("Authentication successful!")
                    st.rerun()
                else:
                    st.error("Invalid credentials. Try: admin / admin123")
        with st.expander("Demo Credentials"):
            st.markdown(
                "| Role | Username | Password |\n|---|---|---|\n"
                "| Admin | admin | admin123 |\n"
                "| Auditor | auditor | audit123 |\n"
                "| Election Officer | officer | elect123 |\n"
                "| Security Analyst | analyst | sec123 |"
            )
