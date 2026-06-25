"""Module 9 – Report Generator."""

import streamlit as st

from core.scoring import get_kpi_summary
from utils.reports import generate_excel_report, generate_pdf_report, generate_pptx_report
from config.settings import LOGO_PATH


def render(controls_df, risks_df):
    st.markdown('<p class="header-title">Report Generator</p>', unsafe_allow_html=True)
    st.caption("Generate professional audit reports with CAP AI branding")

    kpi = get_kpi_summary(controls_df)

    col1, col2 = st.columns([1, 2])
    with col1:
        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), width=150)
        st.markdown("**Report includes:**")
        st.markdown(
            "- CAP AI Logo & Branding\n"
            "- Executive Summary\n"
            "- Compliance Score & Maturity\n"
            "- Key Findings\n"
            "- Risk Register\n"
            "- Gap Analysis Data\n"
            "- AI Recommendations"
        )

    with col2:
        st.subheader("Report Preview – Executive Summary")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Compliance", f"{kpi['compliance_pct']}%")
        c2.metric("Security Score", f"{kpi['security_score']}%")
        c3.metric("Maturity", kpi["maturity"])
        c4.metric("High Risks", kpi["high_risks"])

        failing = controls_df[controls_df["Status"].isin(["Non-Compliant", "Partial"])]
        st.markdown(f"**{len(failing)} controls** require attention across **{failing['Category'].nunique()} domains**.")

    st.markdown("---")
    st.subheader("Download Reports")

    c1, c2, c3 = st.columns(3)
    with c1:
        pdf_data = generate_pdf_report(controls_df, risks_df, kpi, LOGO_PATH)
        st.download_button(
            "Download PDF Report", pdf_data,
            f"CAP_AI_Election_Security_Report.pdf", "application/pdf",
            use_container_width=True, type="primary",
        )
    with c2:
        xlsx_data = generate_excel_report(controls_df, risks_df, kpi)
        st.download_button(
            "Download Excel Report", xlsx_data,
            f"CAP_AI_Election_Security_Report.xlsx",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )
    with c3:
        pptx_data = generate_pptx_report(controls_df, risks_df, kpi)
        st.download_button(
            "Download PowerPoint", pptx_data,
            f"CAP_AI_Election_Security_Report.pptx",
            "application/vnd.openxmlformats-officedocument.presentationml.presentation",
            use_container_width=True,
        )
