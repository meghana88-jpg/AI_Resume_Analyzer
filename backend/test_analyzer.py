
from analyzer import analyze_resume

resume = """
Python, SQL, HTML, CSS, JavaScript,
Machine Learning, Pandas, NumPy
"""

job_description = """
We need a Data Analyst with Python,
SQL, Excel, Power BI, Pandas and Tableau.
"""

result = analyze_resume(resume, job_description)

print("\n========== RESUME ANALYSIS ==========")
print("Match Score:", result["match_score"], "%")
print("Resume Skills:", result["resume_skills"])
print("Matched Skills:", result["matched_skills"])
print("Missing Skills:", result["missing_skills"])
