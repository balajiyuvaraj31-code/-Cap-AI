"""Module 6 – Live Monitoring Dashboard."""

import random
from datetime import datetime, timedelta

import streamlit as st

from utils.charts import threat_trend_chart
from utils.styling import kpi_card
from config.settings import DANGER, PRIMARY, SUCCESS, WARNING, SECONDARY

try:
    from streamlit_autorefresh import st_autorefresh
    HAS_AUTOREFRESH = True
except ImportError:
    HAS_AUTOREFRESH = False


def _generate_alerts():
    alert_types = [
        ("Failed Login Attempt", "Multiple failed logins from 192.168.1.45", "High"),
        ("Suspicious Activity", "Unusual DNS queries from EMS server", "Critical"),
        ("Critical Alert", "Unauthorized USB device connected to voting workstation", "Critical"),
        ("Vulnerability Detected", "CVE-2026-1234 on election management server", "High"),
        ("Unpatched System", "3 systems missing critical security patches", "Medium"),
        ("Brute Force Attempt", "SSH brute force on firewall management interface", "High"),
        ("Data Exfiltration", "Large outbound transfer from poll book server", "Critical"),
        ("Malware Detected", "Suspicious executable on registrar workstation", "High"),
    ]
    alerts = []
    for i in range(random.randint(4, 8)):
        atype, desc, sev = random.choice(alert_types)
        alerts.append({
            "time": (datetime.now() - timedelta(minutes=random.randint(1, 120))).strftime("%H:%M:%S"),
            "type": atype,
            "description": desc,
            "severity": sev,
        })
    return sorted(alerts, key=lambda x: x["time"], reverse=True)


def render():
    if HAS_AUTOREFRESH:
        count = st_autorefresh(interval=30000, limit=None, key="monitor_refresh")
        if count > 0:
            st.toast("Monitoring data refreshed", icon="🔄")

    st.markdown('<p class="header-title">Live Security Monitoring</p>', unsafe_allow_html=True)
    st.caption("Simulated real-time election infrastructure security monitoring • Auto-refresh: 30s")

    failed_logins = random.randint(12, 45)
    suspicious = random.randint(3, 15)
    critical = random.randint(1, 8)
    vulns = random.randint(5, 25)
    unpatched = random.randint(2, 12)

    cols = st.columns(5)
    metrics = [
        ("Failed Logins", failed_logins, DANGER),
        ("Suspicious Activities", suspicious, WARNING),
        ("Critical Alerts", critical, DANGER),
        ("Vulnerabilities", vulns, WARNING),
        ("Unpatched Systems", unpatched, SECONDARY),
    ]
    for col, (label, val, color) in zip(cols, metrics):
        with col:
            st.markdown(kpi_card(label, val, color=color), unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])
    with col1:
        st.subheader("Real-Time Alerts")
        alerts = _generate_alerts()
        for alert in alerts:
            sev_color = DANGER if alert["severity"] == "Critical" else WARNING if alert["severity"] == "High" else PRIMARY
            st.markdown(
                f'<div class="rec-card">'
                f'<strong style="color:{sev_color};">[{alert["severity"]}]</strong> '
                f'<strong>{alert["type"]}</strong> — {alert["description"]}<br>'
                f'<small style="color:#94A3B8;">{alert["time"]}</small></div>',
                unsafe_allow_html=True,
            )

    with col2:
        st.subheader("Threat Trend (24h)")
        st.plotly_chart(threat_trend_chart(), use_container_width=True)

        st.subheader("Security Events Timeline")
        events = [
            ("14:32", "Firewall blocked inbound scan", SUCCESS),
            ("14:15", "SIEM correlation rule triggered", WARNING),
            ("13:58", "EDR quarantined suspicious file", DANGER),
            ("13:40", "MFA challenge succeeded – admin login", SUCCESS),
            ("13:22", "Network segmentation policy updated", PRIMARY),
        ]
        for time, event, color in events:
            st.markdown(f"**{time}** <span style='color:{color};'>●</span> {event}", unsafe_allow_html=True)
