"""Enterprise theme CSS with glassmorphism and dark mode."""

from config.settings import DANGER, PRIMARY, SECONDARY, SUCCESS, WARNING


def inject_global_css(dark_mode: bool = False):
    import streamlit as st

    bg = "#0F172A" if dark_mode else "#F1F5F9"
    card_bg = "rgba(30, 58, 138, 0.15)" if dark_mode else "rgba(255, 255, 255, 0.75)"
    text = "#F1F5F9" if dark_mode else "#0F172A"
    card_border = "rgba(56, 189, 248, 0.3)" if dark_mode else "rgba(30, 58, 138, 0.12)"
    sidebar_bg = "#0B1F4A" if dark_mode else PRIMARY

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}
        .stApp {{ background: linear-gradient(135deg, {bg} 0%, {'#1E293B' if dark_mode else '#E2E8F0'} 100%); }}
        section[data-testid="stSidebar"] {{
            background: linear-gradient(180deg, {sidebar_bg} 0%, {'#0F172A' if dark_mode else '#1E40AF'} 100%);
        }}
        section[data-testid="stSidebar"] * {{ color: #F8FAFC !important; }}
        section[data-testid="stSidebar"] .stSelectbox label {{ color: #CBD5E1 !important; }}

        .kpi-card {{
            background: {card_bg};
            backdrop-filter: blur(12px);
            border: 1px solid {card_border};
            border-radius: 16px;
            padding: 1.25rem 1.5rem;
            box-shadow: 0 8px 32px rgba(30, 58, 138, 0.08);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            margin-bottom: 0.5rem;
        }}
        .kpi-card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 12px 40px rgba(30, 58, 138, 0.15);
        }}
        .kpi-value {{
            font-size: 2rem;
            font-weight: 700;
            color: {PRIMARY if not dark_mode else SECONDARY};
            line-height: 1.2;
        }}
        .kpi-label {{
            font-size: 0.85rem;
            color: {'#94A3B8' if dark_mode else '#64748B'};
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-top: 0.25rem;
        }}
        .kpi-delta {{
            font-size: 0.8rem;
            margin-top: 0.5rem;
        }}
        .glass-panel {{
            background: {card_bg};
            backdrop-filter: blur(16px);
            border: 1px solid {card_border};
            border-radius: 20px;
            padding: 1.5rem;
            margin: 1rem 0;
        }}
        .header-title {{
            background: linear-gradient(90deg, {PRIMARY}, {SECONDARY});
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 1.75rem;
            font-weight: 700;
        }}
        .maturity-badge {{
            display: inline-block;
            padding: 0.35rem 1rem;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.85rem;
            background: linear-gradient(135deg, {PRIMARY}, {SECONDARY});
            color: white;
        }}
        .rec-card {{
            background: {card_bg};
            border-left: 4px solid {SECONDARY};
            border-radius: 0 12px 12px 0;
            padding: 1rem 1.25rem;
            margin: 0.75rem 0;
        }}
        .status-compliant {{ color: {SUCCESS}; font-weight: 600; }}
        .status-partial {{ color: {WARNING}; font-weight: 600; }}
        .status-non-compliant {{ color: {DANGER}; font-weight: 600; }}
        div[data-testid="stMetric"] {{
            background: {card_bg};
            backdrop-filter: blur(12px);
            border: 1px solid {card_border};
            border-radius: 16px;
            padding: 1rem;
        }}
        .stButton > button[kind="primary"] {{
            background: linear-gradient(135deg, {PRIMARY}, #2563EB);
            border: none;
            border-radius: 10px;
            font-weight: 600;
        }}
        #MainMenu {{ visibility: hidden; }}
        footer {{ visibility: hidden; }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def inject_login_css():
    import streamlit as st

    st.markdown(
        f"""
        <style>
        .stApp {{
            background: linear-gradient(135deg, {PRIMARY} 0%, #2563EB 50%, {SECONDARY} 100%);
        }}
        div[data-testid="stForm"] {{
            background: rgba(255,255,255,0.95);
            backdrop-filter: blur(20px);
            border-radius: 20px;
            padding: 2rem;
            box-shadow: 0 25px 50px rgba(0,0,0,0.25);
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(label: str, value, delta: str = "", color: str = PRIMARY):
    delta_html = f'<div class="kpi-delta" style="color:{SUCCESS};">{delta}</div>' if delta else ""
    return f"""
    <div class="kpi-card">
        <div class="kpi-value" style="color:{color};">{value}</div>
        <div class="kpi-label">{label}</div>
        {delta_html}
    </div>
    """
