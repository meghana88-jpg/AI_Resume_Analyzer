
from resume_parser import extract_resume_text

pdf_path = input("Enter your resume PDF path: ").strip().strip('"')

try:
    text = extract_resume_text(pdf_path)

    print("\n========== EXTRACTED RESUME ==========\n")
    print(text)
    print("\n========== EXTRACTION SUCCESSFUL ==========")

except Exception as error:
    print("Error:", error)
