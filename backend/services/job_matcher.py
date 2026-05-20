import logging
from typing import List, Dict, Any, Tuple

logger = logging.getLogger(__name__)

def match_skills(resume_skills: List[str], job_skills: List[str]) -> Tuple[List[str], List[str], float]:
    """
    Compares the skills extracted from the resume against the skills required in the job description.
    Returns:
        matched_skills: Skills found in both lists.
        missing_skills: Skills required in the job but missing from the resume.
        match_score: The intersection percentage (0 to 100).
    """
    # Use sets to find overlap
    resume_set = set(resume_skills)
    job_set = set(job_skills)
    
    # Calculate intersections
    matched_skills = sorted(list(job_set.intersection(resume_set)))
    missing_skills = sorted(list(job_set.difference(resume_set)))
    
    # Calculate percentage
    if len(job_set) == 0:
        logger.warning("No required job skills found; setting match score to 0.0")
        match_score = 0.0
    else:
        match_score = (len(matched_skills) / len(job_set)) * 100.0
        # Round to 2 decimal places
        match_score = round(match_score, 2)
        
    logger.info(f"Match Score: {match_score}% | Matched: {len(matched_skills)} | Missing: {len(missing_skills)}")
    return matched_skills, missing_skills, match_score
