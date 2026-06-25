"""Module 4 – Excel Import."""

import streamlit as st
import pandas as pd

from config.settings import IMPORT_COLUMNS, STATUS_OPTIONS, RISK_LEVELS
from core.auth import log_audit
from core.data_store import get_controls, update_controls


def validate_import(df: pd.DataFrame) -> tuple:
    errors = []
    warnings = []
    required = ["Control ID", "Control Name", "Category", "Status"]
    for col in required:
        if col not in df.columns:
            errors.append(f"Missing required column: {col}")
    if errors:
        return errors, warnings

    for i, row in df.iterrows():
        if pd.isna(row.get("Control ID")) or str(row.get("Control ID", "")).strip() == "":
            errors.append(f"Row {i + 2}: Missing Control ID")
        if row.get("Status") and row["Status"] not in STATUS_OPTIONS:
            warnings.append(f"Row {i + 2}: Invalid status '{row['Status']}' – will default to Partial")
            df.at[i, "Status"] = "Partial"
        if row.get("Risk") and row["Risk"] not in RISK_LEVELS:
            warnings.append(f"Row {i + 2}: Invalid risk '{row['Risk']}' – will default to Medium")
            df.at[i, "Risk"] = "Medium"
        for col in ["Owner", "Comments"]:
            if col in df.columns and pd.isna(row.get(col)):
                warnings.append(f"Row {i + 2}: Missing {col}")

    return errors, warnings


def render():
    st.markdown('<p class="header-title">Excel Import & Bulk Assessment</p>', unsafe_allow_html=True)
    st.caption("Upload .xlsx, .xls, or .csv files for bulk control assessment")

    st.markdown("**Expected columns:** " + ", ".join(IMPORT_COLUMNS))

    uploaded = st.file_uploader("Upload Assessment File", type=["xlsx", "xls", "csv"])

    if uploaded:
        try:
            if uploaded.name.endswith(".csv"):
                df = pd.read_csv(uploaded)
            else:
                df = pd.read_excel(uploaded)
            st.success(f"Loaded {len(df)} records from {uploaded.name}")

            errors, warnings = validate_import(df)
            if errors:
                st.error("Validation Errors:")
                for e in errors:
                    st.markdown(f"❌ {e}")
            if warnings:
                st.warning("Validation Warnings:")
                for w in warnings[:20]:
                    st.markdown(f"⚠️ {w}")
                if len(warnings) > 20:
                    st.caption(f"... and {len(warnings) - 20} more warnings")

            st.subheader("Data Preview")
            try:
                from st_aggrid import AgGrid, GridOptionsBuilder
                gb = GridOptionsBuilder.from_dataframe(df)
                gb.configure_pagination(enabled=True, paginationPageSize=10)
                gb.configure_default_column(filterable=True, sortable=True, resizable=True)
                grid = gb.build()
                AgGrid(df, gridOptions=grid, height=400, theme="streamlit")
            except ImportError:
                st.dataframe(df, use_container_width=True, hide_index=True)

            if not errors:
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("Import & Replace All Controls", type="primary", use_container_width=True):
                        for col in ["Due Date", "Evidence"]:
                            if col not in df.columns:
                                df[col] = ""
                        update_controls(df)
                        log_audit("Bulk Import", f"Imported {len(df)} controls from {uploaded.name}")
                        st.toast(f"Successfully imported {len(df)} controls!", icon="✅")
                        st.rerun()
                with col2:
                    if st.button("Merge / Update Existing", use_container_width=True):
                        existing = get_controls()
                        merged = existing.set_index("Control ID")
                        incoming = df.set_index("Control ID")
                        merged.update(incoming)
                        new_ids = incoming.index.difference(existing["Control ID"])
                        if len(new_ids) > 0:
                            merged = pd.concat([merged, incoming.loc[new_ids]])
                        result = merged.reset_index()
                        update_controls(result)
                        log_audit("Bulk Update", f"Merged {len(df)} controls from {uploaded.name}")
                        st.toast("Controls merged successfully!", icon="✅")
                        st.rerun()
        except Exception as e:
            st.error(f"Failed to parse file: {e}")

    st.markdown("---")
    st.subheader("Download Sample Template")
    sample = pd.DataFrame({
        "Control ID": ["CISA-EL-001", "CISA-EL-002"],
        "Control Name": ["Security Policies", "MFA Enabled"],
        "Category": ["Governance", "Access Management"],
        "Status": ["Compliant", "Partial"],
        "Risk": ["Low", "Medium"],
        "Owner": ["CISO Office", "IT Security"],
        "Comments": ["Annual review completed", "Rolling out to remaining accounts"],
    })
    csv = sample.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV Template", csv, "cap_ai_import_template.csv", "text/csv")

    buf = __import__("io").BytesIO()
    sample.to_excel(buf, index=False, engine="openpyxl")
    st.download_button("Download Excel Template", buf.getvalue(), "cap_ai_import_template.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
