
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from io import BytesIO
import os
import shutil
import uuid

from backend.resume_parser import extract_resume_text
from backend.analyzer import analyze_resume
from backend.report_generator import generate_pdf_report


# Create FastAPI application
app = FastAPI(
    title="AI Resume Analyzer",
    description="Analyze resumes against job descriptions and generate PDF reports",
    version="2.0.0"
)


# Enable frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Upload folder
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "AI Resume Analyzer API is running!",
        "version": "2.0.0"
    }


# Resume analysis endpoint
@app.post("/analyze")
async def analyze(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    if not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF resume."
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    file_path = os.path.join(
        UPLOAD_DIR,
        f"{uuid.uuid4().hex}.pdf"
    )

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(resume.file, buffer)

        resume_text = extract_resume_text(file_path)

        result = analyze_resume(
            resume_text,
            job_description
        )

        return {
            "filename": resume.filename,
            "analysis": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {error}"
        )

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)

        await resume.close()


# PDF report download endpoint
@app.post("/download-report")
async def download_report(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    if not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF resume."
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    file_path = os.path.join(
        UPLOAD_DIR,
        f"{uuid.uuid4().hex}.pdf"
    )

    try:
        # Save uploaded resume temporarily
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(resume.file, buffer)

        # Extract resume text
        resume_text = extract_resume_text(file_path)

        # Analyze resume
        analysis = analyze_resume(
            resume_text,
            job_description
        )

        # Generate PDF report
        pdf_bytes = generate_pdf_report(
            resume.filename,
            analysis
        )

        # Return downloadable PDF
        return StreamingResponse(
            BytesIO(pdf_bytes),
            media_type="application/pdf",
            headers={
                "Content-Disposition":
                'attachment; filename="ResumeAI_Report.pdf"'
            }
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Report generation failed: {error}"
        )

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)

        await resume.close()
