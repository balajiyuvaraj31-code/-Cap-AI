"""Report generation – PDF, Excel, PowerPoint."""

import io
from datetime import datetime

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from pptx import Presentation
from pptx.util import Inches, Pt


def generate_excel_report(controls_df, risks_df, kpi_summary) -> bytes:
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        controls_df.to_excel(writer, sheet_name="Controls", index=False)
        risks_df.to_excel(writer, sheet_name="Risk Register", index=False)
        summary = pd.DataFrame([kpi_summary])
        summary.to_excel(writer, sheet_name="Executive Summary", index=False)
    output.seek(0)
    return output.getvalue()


def generate_pdf_report(controls_df, risks_df, kpi_summary, logo_path=None) -> bytes:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.75 * inch)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("Title", parent=styles["Heading1"], textColor=colors.HexColor("#1E3A8A"), fontSize=22, spaceAfter=12)
    heading_style = ParagraphStyle("Heading", parent=styles["Heading2"], textColor=colors.HexColor("#1E3A8A"), fontSize=14, spaceAfter=8)
    body_style = styles["Normal"]

    elements = []
    elements.append(Paragraph("CAP AI – Election Cybersecurity Posture Monitor", title_style))
    elements.append(Paragraph(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", body_style))
    elements.append(Paragraph("Powered by Valetda.com", body_style))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph("Executive Summary", heading_style))
    summary_data = [
        ["Metric", "Value"],
        ["Total Controls", str(kpi_summary.get("total_controls", 0))],
        ["Compliant Controls", str(kpi_summary.get("compliant", 0))],
        ["Non-Compliant Controls", str(kpi_summary.get("non_compliant", 0))],
        ["Overall Compliance %", f"{kpi_summary.get('compliance_pct', 0)}%"],
        ["Security Score", f"{kpi_summary.get('security_score', 0)}"],
        ["Maturity Level", kpi_summary.get("maturity", "N/A")],
        ["High Risks", str(kpi_summary.get("high_risks", 0))],
    ]
    t = Table(summary_data, colWidths=[3 * inch, 2 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F1F5F9")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
    ]))
    elements.append(t)
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph("Key Findings", heading_style))
    non_compliant = controls_df[controls_df["Status"] == "Non-Compliant"]
    for _, row in non_compliant.head(10).iterrows():
        elements.append(Paragraph(
            f"• [{row['Control ID']}] {row['Control Name']} – {row['Risk']} Risk ({row['Category']})",
            body_style,
        ))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph("Risk Register Summary", heading_style))
    for _, row in risks_df.head(8).iterrows():
        elements.append(Paragraph(
            f"• [{row['Risk ID']}] {row['Risk Description']} – Score: {row['Risk Score']} ({row['Status']})",
            body_style,
        ))

    doc.build(elements)
    buffer.seek(0)
    return buffer.getvalue()


def generate_pptx_report(controls_df, risks_df, kpi_summary) -> bytes:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Title slide
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    txBox = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11), Inches(2))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "CAP AI"
    p.font.size = Pt(44)
    p.font.bold = True
    p2 = tf.add_paragraph()
    p2.text = "Election Cybersecurity Posture Monitor"
    p2.font.size = Pt(24)
    p3 = tf.add_paragraph()
    p3.text = f"Report Date: {datetime.now().strftime('%B %d, %Y')}"
    p3.font.size = Pt(14)

    # Executive summary slide
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])
    txBox2 = slide2.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(6))
    tf2 = txBox2.text_frame
    tf2.paragraphs[0].text = "Executive Summary"
    tf2.paragraphs[0].font.size = Pt(28)
    tf2.paragraphs[0].font.bold = True
    for key, val in [
        ("Compliance", f"{kpi_summary.get('compliance_pct', 0)}%"),
        ("Security Score", kpi_summary.get("security_score", 0)),
        ("Maturity", kpi_summary.get("maturity", "N/A")),
        ("High Risks", kpi_summary.get("high_risks", 0)),
        ("Total Controls", kpi_summary.get("total_controls", 0)),
    ]:
        p = tf2.add_paragraph()
        p.text = f"  {key}: {val}"
        p.font.size = Pt(18)

    # Findings slide
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])
    txBox3 = slide3.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(6))
    tf3 = txBox3.text_frame
    tf3.paragraphs[0].text = "Key Findings & Recommendations"
    tf3.paragraphs[0].font.size = Pt(28)
    tf3.paragraphs[0].font.bold = True
    non_compliant = controls_df[controls_df["Status"].isin(["Non-Compliant", "Partial"])]
    for _, row in non_compliant.head(8).iterrows():
        p = tf3.add_paragraph()
        p.text = f"  [{row['Status']}] {row['Control Name']} – {row['Risk']} Risk"
        p.font.size = Pt(14)

    buffer = io.BytesIO()
    prs.save(buffer)
    buffer.seek(0)
    return buffer.getvalue()
