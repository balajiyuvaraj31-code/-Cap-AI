"""Plotly chart builders for dashboards."""

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from config.settings import DANGER, PRIMARY, SECONDARY, SUCCESS, WARNING


def compliance_gauge(score: float, title: str = "Overall Compliance"):
    color = SUCCESS if score >= 80 else WARNING if score >= 50 else DANGER
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=score,
        title={"text": title, "font": {"size": 18, "color": PRIMARY}},
        delta={"reference": 80, "increasing": {"color": SUCCESS}, "decreasing": {"color": DANGER}},
        gauge={
            "axis": {"range": [0, 100], "tickwidth": 1},
            "bar": {"color": color},
            "bgcolor": "white",
            "borderwidth": 2,
            "bordercolor": PRIMARY,
            "steps": [
                {"range": [0, 40], "color": "rgba(239,68,68,0.2)"},
                {"range": [40, 70], "color": "rgba(245,158,11,0.2)"},
                {"range": [70, 100], "color": "rgba(16,185,129,0.2)"},
            ],
            "threshold": {"line": {"color": PRIMARY, "width": 4}, "thickness": 0.75, "value": 80},
        },
    ))
    fig.update_layout(height=320, margin=dict(t=60, b=20, l=30, r=30), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig


def radar_chart(domain_scores: dict):
    categories = list(domain_scores.keys())
    values = list(domain_scores.values())
    if not categories:
        return go.Figure()
    categories.append(categories[0])
    values.append(values[0])
    fig = go.Figure(data=go.Scatterpolar(
        r=values, theta=categories, fill="toself",
        fillcolor="rgba(56,189,248,0.3)", line=dict(color=PRIMARY, width=2),
    ))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        showlegend=False, height=400,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        title={"text": "Domain Security Posture", "font": {"color": PRIMARY}},
    )
    return fig


def risk_heatmap(controls_df: pd.DataFrame):
    if controls_df.empty:
        return go.Figure()
    risk_order = {"Critical": 4, "High": 3, "Medium": 2, "Low": 1}
    status_order = {"Non-Compliant": 0, "Partial": 1, "Compliant": 2}
    df = controls_df.copy()
    df["risk_num"] = df["Risk"].map(risk_order).fillna(1)
    df["status_num"] = df["Status"].map(status_order).fillna(0)
    pivot = df.groupby(["Category", "Risk"]).size().reset_index(name="count")
    fig = px.density_heatmap(
        pivot, x="Risk", y="Category", z="count",
        color_continuous_scale=[[0, SUCCESS], [0.5, WARNING], [1, DANGER]],
        title="Risk Heatmap by Category",
    )
    fig.update_layout(height=400, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig


def trend_chart():
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    scores = [62, 65, 68, 71, 74, 78]
    compliance = [45, 48, 52, 55, 58, 62]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=months, y=scores, mode="lines+markers", name="Security Score", line=dict(color=PRIMARY, width=3)))
    fig.add_trace(go.Scatter(x=months, y=compliance, mode="lines+markers", name="Compliance %", line=dict(color=SECONDARY, width=3, dash="dot")))
    fig.update_layout(
        title="Compliance & Security Trend", height=350,
        legend=dict(orientation="h", y=1.1),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(range=[0, 100]),
    )
    return fig


def department_compliance(domain_scores: dict):
    if not domain_scores:
        return go.Figure()
    df = pd.DataFrame({"Department": list(domain_scores.keys()), "Compliance": list(domain_scores.values())})
    colors = [SUCCESS if v >= 80 else WARNING if v >= 50 else DANGER for v in df["Compliance"]]
    fig = go.Figure(go.Bar(
        x=df["Department"], y=df["Compliance"],
        marker_color=colors, text=df["Compliance"], texttemplate="%{text}%", textposition="outside",
    ))
    fig.update_layout(
        title="Department-wise Compliance", height=380, yaxis=dict(range=[0, 110]),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def infrastructure_risk_matrix(controls_df: pd.DataFrame):
    if controls_df.empty:
        return go.Figure()
    likelihood_map = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}
    impact_map = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}
    df = controls_df.copy()
    df["Likelihood"] = df["Risk"].map(likelihood_map).fillna(2)
    df["Impact"] = df["Status"].map({"Non-Compliant": 4, "Partial": 2, "Compliant": 1}).fillna(2)
    fig = px.scatter(
        df, x="Likelihood", y="Impact", color="Category", size=[15] * len(df),
        hover_data=["Control Name", "Status", "Risk"],
        title="Election Infrastructure Risk Matrix",
        color_discrete_sequence=px.colors.qualitative.Set2,
    )
    fig.update_layout(height=400, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig


def risk_register_heatmap(risks_df: pd.DataFrame):
    if risks_df.empty:
        return go.Figure()
    likelihood_map = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}
    impact_map = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}
    df = risks_df.copy()
    df["L"] = df["Likelihood"].map(likelihood_map).fillna(2)
    df["I"] = df["Impact"].map(impact_map).fillna(2)
    fig = px.scatter(
        df, x="L", y="I", size="Risk Score", color="Status",
        hover_data=["Risk ID", "Risk Description"],
        title="Risk Register Heatmap",
        labels={"L": "Likelihood", "I": "Impact"},
    )
    fig.update_layout(height=380, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig


def threat_trend_chart():
    hours = list(range(24))
    events = [np.random.randint(5, 30) for _ in hours]
    fig = go.Figure(go.Scatter(
        x=hours, y=events, fill="tozeroy",
        line=dict(color=DANGER, width=2), fillcolor="rgba(239,68,68,0.15)",
    ))
    fig.update_layout(
        title="Threat Events (24h)", height=300,
        xaxis_title="Hour", yaxis_title="Events",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def resilience_dashboard(scores: dict):
    labels = list(scores.keys())
    values = list(scores.values())
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=labels, y=values,
        marker=dict(color=values, colorscale=[[0, DANGER], [0.5, WARNING], [1, SUCCESS]], cmin=0, cmax=100),
        text=[f"{v}%" for v in values], textposition="outside",
    ))
    fig.update_layout(
        title="Cyber Resilience Index", height=400, yaxis=dict(range=[0, 110]),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig
