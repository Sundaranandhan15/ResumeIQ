from pydantic import BaseModel, Field
from typing import List

class AnalysisResponse(BaseModel):
    match_score: float = Field(..., description="The matching percentage (0 to 100) between the resume and job description.", ge=0.0, le=100.0)
    matched_skills: List[str] = Field(..., description="List of skills present in both the resume and the job description.")
    missing_skills: List[str] = Field(..., description="List of skills requested in the job description but missing from the resume.")
    ai_suggestions: List[str] = Field(..., description="5 concrete, actionable suggestions for improving the resume.")
    summary: str = Field(..., description="A 2-3 sentence AI summary of the alignment and recommendation.")

class HealthResponse(BaseModel):
    status: str = Field("ok", description="Status of the API service.")
