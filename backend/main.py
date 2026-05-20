import logging
from fastapi import FastAPI, UploadFile, File, Form, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Import our pydantic schemas
from models.schemas import AnalysisResponse, HealthResponse

# Import services
from services.pdf_parser import extract_text_from_pdf
from services.skill_extractor import extract_skills
from services.job_matcher import match_skills
from services.ai_advisor import generate_ai_feedback

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Initialize FastAPI application
app = FastAPI(
    title="ResumeIQ Backend API",
    description="FastAPI service for parsing PDF resumes, extracting technical skills, matching with job descriptions, and acquiring AI feedback.",
    version="1.0.0"
)

# Enable CORS for frontend integration
# Allow origin localhost:5173 (standard Vite React port)
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "*" # Fallback wildcard for local containers / custom ports
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health", response_model=HealthResponse)
@app.post("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint to verify backend service connectivity and status."""
    return HealthResponse(status="ok")

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_resume(
    resume: UploadFile = File(..., description="The candidate's resume in PDF format"),
    job_description: str = Form(..., description="The description of the target job role")
):
    """
    Accepts an uploaded PDF resume and a textual job description.
    Parses the PDF, extracts skills, runs the job matcher, fetches AI feedback,
    and returns a structured analysis dashboard JSON.
    """
    logger.info(f"Received analysis request. Resume file: {resume.filename}")
    
    # 1. Input Validation: Check file type
    if not resume.filename.lower().endswith(".pdf"):
        logger.warning(f"Rejected non-pdf file upload attempt: {resume.filename}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file format. Please upload a valid PDF resume."
        )
        
    # Check if job description is empty
    if not job_description.strip():
        logger.warning("Empty job description provided.")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Job description cannot be empty."
        )

    # 2. Parse PDF Resume
    try:
        pdf_bytes = await resume.read()
        resume_text = extract_text_from_pdf(pdf_bytes)
        
        if not resume_text.strip():
            logger.warning("No readable text could be extracted from the PDF resume.")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Could not extract text from the PDF resume. Ensure it is not an image-only PDF and has readable text."
            )
    except ValueError as val_err:
        logger.error(f"Text extraction failed: {str(val_err)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(val_err)
        )
    except Exception as e:
        logger.error(f"Unexpected error parsing PDF: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while parsing the resume: {str(e)}"
        )

    # 3. Extract Technical Skills
    try:
        resume_skills, job_skills = extract_skills(resume_text, job_description)
    except Exception as e:
        logger.error(f"Skill extraction failed: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to extract skills from the provided text inputs."
        )

    # 4. Perform Job Matching
    try:
        matched_skills, missing_skills, match_score = match_skills(resume_skills, job_skills)
    except Exception as e:
        logger.error(f"Job matching calculation failed: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to calculate match metrics."
        )

    # 5. Acquire AI Suggestions & Cohesive Alignment Summary
    try:
        ai_suggestions, summary = generate_ai_feedback(resume_text, job_description, missing_skills)
    except Exception as e:
        logger.error(f"AI Advisor recommendation failed: {str(e)}", exc_info=True)
        # We shouldn't fail the request completely if AI fails, fallback is already in ai_advisor, 
        # but in case it escapes, let's provide a hard fallback:
        ai_suggestions = [
            "Highlight your impact and metrics in previous job descriptions.",
            "Tailor your skills section to include all major missing keywords.",
            "Build robust portfolio projects demonstrating the target skills.",
            "Earn certifications in your missing tools to demonstrate capability.",
            "Ensure links to GitHub and professional profiles are easy to find."
        ]
        summary = "Resume shows moderate alignment. Focus on detailing projects matching missing skill sets."

    logger.info("Resume analysis successfully compiled and completed.")
    
    # Return structured response matching AnalysisResponse schema
    return AnalysisResponse(
        match_score=match_score,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        ai_suggestions=ai_suggestions,
        summary=summary
    )
