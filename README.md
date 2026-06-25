# CAP AI – Election Cybersecurity Posture Monitor

Enterprise-grade Streamlit application for assessing election cybersecurity readiness against **CISA Election Security Guidelines**.

**Powered by [Valetda.com](https://valetda.com)**

## Features

| Module | Description |
|---|---|
| Executive Dashboard | KPI tiles, risk heatmap, compliance gauge, radar chart, trends |
| CISA Checklist | 28 controls across 7 domains with evidence upload |
| Posture Scoring | Domain scores, maturity levels, gauge charts |
| Excel Import | Bulk .xlsx/.xls/.csv import with validation |
| Risk Register | Filterable risk table with heatmap visualization |
| Live Monitoring | Simulated SOC dashboard with 30s auto-refresh |
| Gap Analysis | Current vs target state comparison |
| AI Recommendations | Rule-based remediation guidance |
| Report Generator | PDF, Excel, PowerPoint exports |
| Resilience Index | Executive cyber resilience metrics |
| Admin Panel | Users, roles, assessments, audit logs |

## Quick Start

```bash
cd cap-ai-election-monitor
pip install -r requirements.txt
streamlit run app.py
```

Open **http://localhost:8501**

## Demo Credentials

| Role | Username | Password |
|---|---|---|
| Admin | admin | admin123 |
| Auditor | auditor | audit123 |
| Election Officer | officer | elect123 |
| Security Analyst | analyst | sec123 |

## Docker

```bash
docker build -t cap-ai-election-monitor .
docker run -p 8501:8501 cap-ai-election-monitor
```

## Logo

Place your CAP AI logo at `assets/cap_ai_logo.svg` (or `.png`). A default SVG is included.

## Tech Stack

- Streamlit, streamlit-option-menu, streamlit-aggrid
- Plotly, Altair, Pandas, OpenPyXL
- ReportLab, python-pptx
- streamlit-autorefresh

## SaaS Frameworks (Sidebar Selector)

The platform supports multiple audit modules for future expansion:
Election Cybersecurity, Banking Audit, ISO 27001, NIST CSF, CISA, RBI, SOC 2, TPRA, Vulnerability Management, AI Compliance Copilot.

## License

© 2026 CAP AI · Valetda.com
