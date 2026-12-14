
import csv
import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, PageBreak
)

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPORT_DIR = os.path.join(BASE_DIR, "sql", "exports")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

# Read CSV files
def read_csv(filename):
    path = os.path.join(EXPORT_DIR, filename)
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.reader(file))

kpi = read_csv("overall_hr_kpis.csv")[0]
departments = read_csv("department_attrition_summary.csv")
job_roles = read_csv("job_role_attrition_summary.csv")

# Create PDF
output_path = os.path.join(
    REPORT_DIR, "HR_Analytics_Final_Report.pdf"
)

pdf = SimpleDocTemplate(
    output_path,
    pagesize=A4,
    rightMargin=40,
    leftMargin=40,
    topMargin=45,
    bottomMargin=45
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "MainTitle",
    parent=styles["Title"],
    fontSize=22,
    leading=28,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=12
)

subtitle_style = ParagraphStyle(
    "Subtitle",
    parent=styles["Normal"],
    fontSize=12,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#555555"),
    spaceAfter=25
)

heading_style = ParagraphStyle(
    "SectionHeading",
    parent=styles["Heading2"],
    fontSize=14,
    leading=18,
    textColor=colors.HexColor("#17365D"),
    spaceBefore=15,
    spaceAfter=8
)

body_style = styles["BodyText"]

story = []

# Cover heading
story.append(Spacer(1, 1.2 * inch))
story.append(Paragraph("HR EMPLOYEE ANALYTICS", title_style))
story.append(
    Paragraph("Final Project Report", subtitle_style)
)
story.append(Paragraph(
    "Employee Attrition and Workforce Analysis",
    ParagraphStyle(
        "Center",
        parent=body_style,
        alignment=TA_CENTER,
        fontSize=11
    )
))
story.append(Spacer(1, 0.5 * inch))

story.append(Paragraph(
    "<b>Tools Used</b><br/>"
    "Microsoft Excel | MySQL | Python | Power BI",
    ParagraphStyle(
        "Tools",
        parent=body_style,
        alignment=TA_CENTER,
        leading=20
    )
))

story.append(PageBreak())

# Project overview
story.append(Paragraph("1. Project Overview", heading_style))
story.append(Paragraph(
    "This project analyzes employee workforce data to understand "
    "employee attrition, department performance, job role trends, "
    "and overall HR metrics. The objective is to identify workforce "
    "patterns and provide data-driven recommendations.",
    body_style
))

# Overall KPIs
story.append(Paragraph("2. Overall HR KPIs", heading_style))

kpi_names = [
    "Total Employees",
    "Employees Left",
    "Active Employees",
    "Attrition Rate (%)",
    "Average Age",
    "Average Salary",
    "Average Experience (Years)"
]

kpi_data = [["KPI", "Value"]]

for name, value in zip(kpi_names, kpi):
    kpi_data.append([name, value])

kpi_table = Table(kpi_data, colWidths=[260, 220], repeatRows=1)
kpi_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 7),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1),
     [colors.white, colors.HexColor("#EAF0F8")])
]))
story.append(kpi_table)

# Department analysis
story.append(Paragraph(
    "3. Department-wise Attrition Analysis", heading_style
))

dept_data = [[
    "Department", "Total", "Left", "Active", "Attrition %"
]]

for row in departments:
    dept_data.append(row)

dept_table = Table(
    dept_data,
    colWidths=[115, 75, 65, 75, 90],
    repeatRows=1
)

dept_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("FONTSIZE", (0, 0), (-1, -1), 8),
    ("PADDING", (0, 0), (-1, -1), 6),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1),
     [colors.white, colors.HexColor("#EAF0F8")])
]))

story.append(dept_table)

# Job role analysis
story.append(Paragraph(
    "4. Job Role-wise Attrition Analysis", heading_style
))

role_data = [[
    "Job Role", "Total", "Left", "Attrition %"
]]

for row in job_roles:
    role_data.append(row)

role_table = Table(
    role_data,
    colWidths=[180, 90, 90, 100],
    repeatRows=1
)

role_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("FONTSIZE", (0, 0), (-1, -1), 8),
    ("PADDING", (0, 0), (-1, -1), 6),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1),
     [colors.white, colors.HexColor("#EAF0F8")])
]))

story.append(role_table)

# Business insights
story.append(Paragraph("5. Key Business Insights", heading_style))

insights = [
    "Overall employee attrition rate is 18.70%.",
    "Finance has the highest department attrition rate at 19.93%.",
    "HR has the lowest department attrition rate at 17.03%.",
    "Business Analysts have the highest job-role attrition rate at 19.74%.",
    "HR Executives have the lowest job-role attrition rate at 17.89%."
]

for item in insights:
    story.append(Paragraph("- " + item, body_style))
    story.append(Spacer(1, 5))

# Recommendations
story.append(Paragraph("6. Business Recommendations", heading_style))

recommendations = [
    "Investigate employee turnover in the Finance department.",
    "Understand workload and career growth concerns among Business Analysts.",
    "Conduct regular employee satisfaction surveys.",
    "Improve employee engagement and retention programs.",
    "Monitor attrition trends through periodic HR dashboards."
]

for i, item in enumerate(recommendations, 1):
    story.append(Paragraph(
        f"{i}. {item}", body_style
    ))
    story.append(Spacer(1, 5))

# Tools and conclusion
story.append(Paragraph(
    "7. Tools and Technologies Used", heading_style
))
story.append(Paragraph(
    "Microsoft Excel, MySQL, Python and Power BI.",
    body_style
))

story.append(Paragraph("8. Conclusion", heading_style))
story.append(Paragraph(
    "This HR Employee Analytics project demonstrates how data "
    "analytics can help organizations understand workforce trends "
    "and employee attrition. The findings can support HR teams in "
    "developing employee retention strategies and making informed "
    "business decisions.",
    body_style
))

# Footer
def add_footer(canvas, document):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawCentredString(
        A4[0] / 2, 25,
        f"HR Employee Analytics | Page {document.page}"
    )
    canvas.restoreState()

# Generate PDF
pdf.build(
    story,
    onFirstPage=add_footer,
    onLaterPages=add_footer
)

print("SUCCESS: PDF report created!")
print("File:", output_path)
