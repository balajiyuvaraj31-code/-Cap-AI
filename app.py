"""
CAP AI – Election Cybersecurity Posture Monitor
Enterprise-grade Streamlit application for election security assessment.
Powered by Valetda.com
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import streamlit as st
from streamlit_option_menu import option_menu

from config.settings import FRAMEWORKS, LOGO_PATH
from core.auth import init_session_state, logout, render_login_page
from core.data_store import get_controls, get_risks, init_data
from utils.styling import inject_global_css

from modules import (
    executive_dashboard,
    checklist,
    posture_scoring,
    excel_import,
    risk_register,
    live_monitoring,
    gap_analysis,
    ai_recommendations,
    report_generator,
    admin_panel,
    resilience_index,
)

st.set_page_config(
    page_title="CAP AI – Election Cybersecurity Monitor",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_session_state()

if not st.session_state.authenticated:
    render_login_page(LOGO_PATH)
    st.stop()

init_data()
inject_global_css(st.session_state.dark_mode)

# ── Sidebar ──
with st.sidebar:
    if LOGO_PATH.exists():
        st.image(str(LOGO_PATH), use_container_width=True)
    st.markdown("### CAP AI")
    st.caption("Election Cybersecurity Posture Monitor")
    st.caption("Valetda.com")

    st.session_state.framework = st.selectbox(
        "Audit Framework",
        list(FRAMEWORKS.keys()),
        index=0,
    )

    selected = option_menu(
        menu_title="Navigation",
        options=[
            "Executive Dashboard",
            "CISA Checklist",
            "Posture Scoring",
            "Excel Import",
            "Risk Register",
            "Live Monitoring",
            "Gap Analysis",
            "AI Recommendations",
            "Report Generator",
            "Resilience Index",
            "Admin Panel",
        ],
        icons=[
            "speedometer2", "check2-square", "bar-chart-line", "file-earmark-spreadsheet",
            "exclamation-triangle", "broadcast", "diagram-3", "robot",
            "file-earmark-pdf", "shield-check", "gear",
        ],
        menu_icon="shield-lock",
        default_index=0,
        styles={
            "container": {"padding": "0", "background-color": "transparent"},
            "icon": {"color": "#38BDF8", "font-size": "16px"},
            "nav-link": {
                "font-size": "14px",
                "text-align": "left",
                "margin": "2px 0",
                "padding": "8px 12px",
                "border-radius": "8px",
            },
            "nav-link-selected": {"background-color": "rgba(56,189,248,0.25)"},
        },
    )

    st.markdown("---")
    st.session_state.dark_mode = st.toggle("Dark Mode", value=st.session_state.dark_mode)
    st.markdown(f"**User:** {st.session_state.user}")
    st.markdown(f"**Role:** {st.session_state.role}")
    if st.button("Sign Out", use_container_width=True):
        logout()
        st.rerun()

controls_df = get_controls()
risks_df = get_risks()

# ── Route to modules ──
if selected == "Executive Dashboard":
    executive_dashboard.render(controls_df)
elif selected == "CISA Checklist":
    checklist.render()
elif selected == "Posture Scoring":
    posture_scoring.render(controls_df)
elif selected == "Excel Import":
    excel_import.render()
elif selected == "Risk Register":
    risk_register.render()
elif selected == "Live Monitoring":
    live_monitoring.render()
elif selected == "Gap Analysis":
    gap_analysis.render(controls_df)
elif selected == "AI Recommendations":
    ai_recommendations.render(controls_df)
elif selected == "Report Generator":
    report_generator.render(controls_df, risks_df)
elif selected == "Resilience Index":
    resilience_index.render(controls_df)
elif selected == "Admin Panel":
    admin_panel.render()

# Footer
st.markdown("---")
st.caption("© 2026 CAP AI · Valetda.com · Election Cybersecurity Posture Monitor")
