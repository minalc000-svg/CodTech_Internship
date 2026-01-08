import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Read data from CSV
data = pd.read_csv("data.csv")

# Analysis
average_marks = data["Marks"].mean()
highest_marks = data["Marks"].max()
lowest_marks = data["Marks"].min()

# Create PDF
pdf = canvas.Canvas("student_report.pdf", pagesize=A4)
width, height = A4

pdf.setFont("Helvetica-Bold", 16)
pdf.drawString(200, height - 50, "Student Performance Report")

pdf.setFont("Helvetica", 12)
pdf.drawString(50, height - 100, "Student Marks:")

y = height - 130
for index, row in data.iterrows():
    pdf.drawString(60, y, f"{row['Name']} : {row['Marks']}")
    y -= 20

pdf.drawString(50, y - 20, f"Average Marks: {average_marks:.2f}")
pdf.drawString(50, y - 40, f"Highest Marks: {highest_marks}")
pdf.drawString(50, y - 60, f"Lowest Marks: {lowest_marks}")

pdf.save()

print("PDF Report Generated Successfully!")