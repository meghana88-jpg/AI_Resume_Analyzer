from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os

os.makedirs("uploads", exist_ok=True)

file_path = "uploads/meghana_resume.pdf"

c = canvas.Canvas(file_path, pagesize=A4)

c.setFont("Helvetica-Bold", 20)
c.drawString(50, 800, "Meghana - Sample Resume")

c.setFont("Helvetica", 12)

details = [
    "Education: B.Tech - Artificial Intelligence and Machine Learning",
    "Skills: Python, SQL, HTML, CSS, JavaScript",
    "Technical Skills: Machine Learning, Pandas, NumPy",
    "Projects: AI Resume Analyzer",
    "Experience: Student Developer",
    "Career Goal: AI/ML Engineer"
]

y = 750

for line in details:
    c.drawString(50, y, line)
    y -= 35

c.save()

print("Sample resume created successfully!")