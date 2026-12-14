
import csv
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPORT_DIR = os.path.join(BASE_DIR, "sql", "exports")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

# Read CSV files
def read_csv(filename):
    path = os.path.join(EXPORT_DIR, filename)
    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.reader(file))

kpi = read_csv("overall_hr_kpis.csv")[0]
departments = read_csv("department_attrition_summary.csv")
job_roles = read_csv("job_role_attrition_summary.csv")

# Create document
doc = Document()

# Page setup
section = doc.sections[0]
section.top_margin = Inches(0.7)
section.bottom_margin = Inches(0.7)

# Default font
style = doc.styles["Normal"]
style.font.name = "Arial"
style.font.size = Pt(10)

# Title
title = doc.add_heading("HR EMPLOYEE ANALYTICS REPORT", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph(
    "Employee Attrition and Workforce Analysis"
)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph("")

# 1. Project overview
doc.add_heading("1. Project Overview", level=1)
doc.add_paragraph(
    "This project analyzes employee workforce data to understand "
    "employee attrition, department performance, job role trends, "
    "and overall HR metrics. The objective is to identify workforce "
    "patterns and provide data-driven recommendations."
)

# 2. Overall KPIs
doc.add_heading("2. Overall HR KPIs", level=1)

kpi_names = [
    "Total Employees",
    "Employees Left",
    "Active Employees",
    "Attrition Rate (%)",
    "Average Age",
    "Average Salary",
    "Average Experience (Years)"
]

table = doc.add_table(rows=1, cols=2)
table.style = "Light Shading Accent 1"
table.rows[0].cells[0].text = "KPI"
table.rows[0].cells[1].text = "Value"

for name, value in zip(kpi_names, kpi):
    cells = table.add_row().cells
    cells[0].text = name
    cells[1].text = value

# 3. Department analysis
doc.add_heading("3. Department-wise Attrition Analysis", level=1)

table = doc.add_table(rows=1, cols=5)
table.style = "Light Shading Accent 1"

headers = [
    "Department", "Total Employees",
    "Employees Left", "Active Employees", "Attrition %"
]

for i, header in enumerate(headers):
    table.rows[0].cells[i].text = header

for row in departments:
    cells = table.add_row().cells
    for i, value in enumerate(row):
        cells[i].text = value

# 4. Job role analysis
doc.add_heading("4. Job Role-wise Attrition Analysis", level=1)

table = doc.add_table(rows=1, cols=4)
table.style = "Light Shading Accent 1"

headers = ["Job Role", "Total Employees", "Employees Left", "Attrition %"]

for i, header in enumerate(headers):
    table.rows[0].cells[i].text = header

for row in job_roles:
    cells = table.add_row().cells
    for i, value in enumerate(row):
        cells[i].text = value

# 5. Business insights
doc.add_heading("5. Key Business Insights", level=1)

insights = [
    "Overall employee attrition rate is 18.70%.",
    "Finance has the highest department attrition rate at 19.93%.",
    "HR has the lowest department attrition rate at 17.03%.",
    "Business Analysts have the highest job-role attrition rate at 19.74%.",
    "HR Executives have the lowest job-role attrition rate at 17.89%."
]

for insight in insights:
    doc.add_paragraph(insight, style="List Bullet")

# 6. Recommendations
doc.add_heading("6. Business Recommendations", level=1)

recommendations = [
    "Investigate employee turnover in the Finance department.",
    "Understand workload and career growth concerns among Business Analysts.",
    "Conduct regular employee satisfaction surveys.",
    "Improve employee engagement and retention programs.",
    "Monitor attrition trends through periodic HR dashboards."
]

for item in recommendations:
    doc.add_paragraph(item, style="List Number")

# 7. Tools
doc.add_heading("7. Tools and Technologies Used", level=1)
doc.add_paragraph(
    "Microsoft Excel | MySQL | Python | Power BI"
)

# 8. Conclusion
doc.add_heading("8. Conclusion", level=1)
doc.add_paragraph(
    "This HR Employee Analytics project demonstrates how data analytics "
    "can help organizations understand workforce trends and employee "
    "attrition. The findings can support HR teams in developing "
    "employee retention strategies and making informed business decisions."
)

# Footer
for sec in doc.sections:
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("HR Employee Analytics | Final Project Report")

# Save report
output_path = os.path.join(REPORT_DIR, "HR_Analytics_Final_Report.docx")
doc.save(output_path)

print("SUCCESS: HR Analytics report created!")
print("File:", output_path)
