"""Session data management for controls and risks."""

import pandas as pd
import streamlit as st

from core.controls_data import build_default_controls, build_default_risks


def init_data():
    if "controls_df" not in st.session_state:
        st.session_state.controls_df = pd.DataFrame(build_default_controls())
    if "risks_df" not in st.session_state:
        st.session_state.risks_df = pd.DataFrame(build_default_risks())
    if "assessments" not in st.session_state:
        st.session_state.assessments = [
            {"id": "ASM-001", "name": "Q2 2026 Election Security Assessment", "status": "In Progress", "created": "2026-06-01"},
            {"id": "ASM-002", "name": "Annual CISA Compliance Review", "status": "Completed", "created": "2026-03-15"},
        ]


def get_controls() -> pd.DataFrame:
    return st.session_state.controls_df.copy()


def update_controls(df: pd.DataFrame):
    st.session_state.controls_df = df.copy()


def get_risks() -> pd.DataFrame:
    return st.session_state.risks_df.copy()


def update_risks(df: pd.DataFrame):
    st.session_state.risks_df = df.copy()
