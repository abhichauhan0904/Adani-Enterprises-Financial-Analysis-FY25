from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Reports" / "Adani_Enterprises_FY25_Financial_Analysis.pdf"

doc = SimpleDocTemplate(str(OUT), pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCenter", parent=styles["Title"], alignment=TA_CENTER, fontName="Helvetica-Bold"))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], textColor=colors.HexColor("#D97706")))

story = [
    Paragraph("Adani Enterprises Limited", styles["TitleCenter"]),
    Paragraph("FY2024-25 Financial Analysis", styles["TitleCenter"]),
    Spacer(1, 0.25 * inch),
    Paragraph("Executive Summary", styles["Heading1"]),
    Paragraph(
        "Adani Enterprises was in an aggressive infrastructure investment phase in FY25. "
        "Revenue grew modestly while reported profitability increased materially. "
        "The FY25 result includes a ₹3,946 crore exceptional gain from the Adani Wilmar OFS.",
        styles["BodyText"],
    ),
]

table_data = [
    ["Metric", "FY24", "FY25", "Change"],
    ["Revenue (₹ Cr)", "96,420.98", "97,894.75", "+1.5%"],
    ["Net Profit (₹ Cr)", "3,335.27", "8,004.99", "+140%"],
    ["Total Assets (₹ Cr)", "1,60,732", "1,98,136", "+23%"],
    ["Total Equity (₹ Cr)", "44,186", "56,470", "+27.8%"],
    ["LT Borrowings (₹ Cr)", "43,718", "64,601", "+48%"],
]
t = Table(table_data, repeatRows=1, colWidths=[2.2*inch, 1.1*inch, 1.1*inch, 1.0*inch])
t.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1F2937")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#FFF7ED")]),
    ("ALIGN", (1,1), (-1,-1), "RIGHT"),
]))
story += [Spacer(1, 0.18*inch), t, Spacer(1, 0.25*inch)]

story += [
    Paragraph("Key Ratio Findings", styles["Heading1"]),
    Paragraph("<b>Liquidity:</b> Current ratio 0.86, quick ratio 0.64, and cash ratio 0.11.", styles["BodyText"]),
    Paragraph("<b>Solvency:</b> Debt-equity ratio increased from 1.13x to 1.35x.", styles["BodyText"]),
    Paragraph("<b>Coverage:</b> DSCR improved to 2.61x; ISCR was 3.41x.", styles["BodyText"]),
    Paragraph("<b>Efficiency:</b> Debtors turnover improved to 11.15x; asset and inventory turnover declined.", styles["BodyText"]),
    Paragraph("<b>Returns:</b> ROA 4.42%, ROCE 12.44%, and ROE 15.87%.", styles["BodyText"]),
    Spacer(1, 0.25*inch),
    Paragraph("Business Recommendations", styles["Heading1"]),
    Paragraph("1. Accelerate monetization of completed capex.", styles["BodyText"]),
    Paragraph("2. Match debt growth to project cash-flow timing.", styles["BodyText"]),
    Paragraph("3. Maintain DSCR and ISCR buffers.", styles["BodyText"]),
    Paragraph("4. Optimize inventory and preserve receivable collection discipline.", styles["BodyText"]),
    Paragraph("5. Report exceptional and adjusted earnings transparently.", styles["BodyText"]),
    Spacer(1, 0.25*inch),
    Paragraph("Conclusion", styles["Heading1"]),
    Paragraph(
        "Headline profitability and return metrics improved, but rising leverage, lower asset turnover, "
        "and limited liquidity require continued monitoring. The central execution priority is to convert "
        "the expanding asset base into sustainable revenue and cash flow.",
        styles["BodyText"],
    ),
]

doc.build(story)
print(OUT)
