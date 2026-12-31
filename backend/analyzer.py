
import re

def extract_skills(text: str) -> list:
    """Find technical skills mentioned in text."""

    skills_database = [
        "python",
        "java",
        "c++",
        "sql",
        "html",
        "css",
        "javascript",
        "react",
        "django",
        "fastapi",
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "pandas",
        "numpy",
        "excel",
        "power bi",
        "tableau",
        "git",
        "github",
        "data analysis",
        "communication",
        "problem solving"
    ]

    text = text.lower()
    found_skills = []

    for skill in skills_database:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def analyze_resume(resume_text: str, job_description: str) -> dict:
    """Compare resume skills with job requirements."""

    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    matched_skills = [
        skill for skill in required_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    if required_skills:
        match_score = round(
            (len(matched_skills) / len(required_skills)) * 100
        )
    else:
        match_score = 0

    return {
        "match_score": match_score,
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
