import os
import json
import logging
from typing import List, Tuple
from groq import Groq

logger = logging.getLogger(__name__)

def generate_ai_feedback(resume_text: str, job_description: str, missing_skills: List[str]) -> Tuple[List[str], str]:
    """
    Calls the Groq API using Llama3-8b-8192 to generate 5 concrete, actionable suggestions 
    and a professional summary based on the resume, job description, and missing skills.
    
    If the Groq API key is missing, invalid, or times out, it gracefully falls back
    to high-fidelity heuristic recommendations.
    """
    api_key = os.environ.get("GROQ_API_KEY")
    
    # Check if the API key is not configured, or is still a placeholder
    if not api_key or "your_groq_api_key" in api_key.lower() or not api_key.strip():
        logger.warning("GROQ_API_KEY environment variable is missing or placeholder. Falling back to local heuristics.")
        return generate_fallback_feedback(missing_skills)

    try:
        client = Groq(api_key=api_key.strip())
        
        system_prompt = (
            "You are a professional technical recruiter and career advancement advisor. "
            "You analyze a candidate's resume, job description, and missing skills to provide "
            "exactly 5 actionable, distinct improvement suggestions and a concise match summary. "
            "You MUST respond ONLY with a valid JSON object matching the requested schema."
        )
        
        # Prepare list of missing skills for prompt
        skills_str = ", ".join(missing_skills) if missing_skills else "None! (Perfect match)"
        
        # Keep prompts concise to avoid excessive tokens and speed up API response
        user_prompt = f"""
Resume Text Snippet:
---
{resume_text[:3000]}
---

Job Description Snippet:
---
{job_description[:3000]}
---

Missing Skills Identified:
---
{skills_str}
---

Generate exactly 5 highly concrete, actionable suggestions on how the candidate can bridge their skill gaps (e.g. by building specific projects, acquiring certifications, or reorganizing their experience bullet points) and a 2-3 sentence summary of their alignment.

You MUST return a JSON object with this exact structure:
{{
  "ai_suggestions": [
    "1. ...",
    "2. ...",
    "3. ...",
    "4. ...",
    "5. ..."
  ],
  "summary": "Alignment summary text..."
}}

Ensure there are exactly 5 strings in the "ai_suggestions" list. Do not include markdown wraps, backticks, or text before/after the JSON.
"""

        logger.info("Calling Groq API (model: llama3-8b-8192) in JSON mode...")
        
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            model="llama3-8b-8192",
            response_format={"type": "json_object"},
            temperature=0.3,
            timeout=12.0 # 12 seconds timeout to keep API fast
        )
        
        response_content = chat_completion.choices[0].message.content
        logger.info("Groq API call completed successfully. Parsing response...")
        
        data = json.loads(response_content)
        suggestions = data.get("ai_suggestions", [])
        summary = data.get("summary", "")
        
        # Validation checks
        if not isinstance(suggestions, list) or len(suggestions) < 5 or not summary:
            raise ValueError("API response did not contain exactly 5 suggestions or a valid summary.")
            
        # Standardize suggestions list to exactly 5 elements and remove any leading number formatting if Llama added it
        cleaned_suggestions = []
        for s in suggestions[:5]:
            suggestion_text = str(s).strip()
            # Remove leading numbers like "1. ", "2. " if present
            suggestion_text = re.sub(r'^\d+\.\s*', '', suggestion_text)
            cleaned_suggestions.append(suggestion_text)
            
        # If we somehow have fewer than 5 after cleanup, fallback can pad them
        while len(cleaned_suggestions) < 5:
            cleaned_suggestions.append("🚀 Highlight your project metrics and outcomes to demonstrate active knowledge.")

        return cleaned_suggestions, str(summary).strip()
        
    except Exception as e:
        logger.error(f"Error in ai_advisor using Groq API: {str(e)}. Triggering local fallback feedback mechanism.", exc_info=True)
        return generate_fallback_feedback(missing_skills)


def generate_fallback_feedback(missing_skills: List[str]) -> Tuple[List[str], str]:
    """
    Generates high-fidelity local suggestions and summaries when Groq API is unavailable.
    Provides excellent context-specific feedback based on the actual missing skills list.
    """
    logger.info("Generating local fallback advice based on missing skills...")
    
    if not missing_skills:
        suggestions = [
            "✨ Perfect Technical Match! Align your resume bullet points using the Google X-Y-Z formula: Accomplished [X] as measured by [Y], by doing [Z].",
            "✨ Detail your leadership and cross-functional team collaboration experiences to stand out among other highly technical candidates.",
            "✨ Ensure your LinkedIn profile and public GitHub portfolio are clean, updated, and prominently linked at the very top of your resume.",
            "✨ Quantify your accomplishments in previous positions with metrics (e.g. 'Optimized CI/CD builds reducing deployment times by 35%').",
            "✨ Tailor your objective or summary section to emphasize your career goals and alignment with this specific company culture."
        ]
        summary = "Your resume demonstrates exceptional alignment with the job requirements, matching all major target skills. You are in an excellent position to apply!"
        return suggestions, summary
        
    suggestions = []
    major_miss = missing_skills[0]
    
    # 1. Project recommendation
    suggestions.append(
        f"🛠️ Construct a robust, hands-on portfolio project that directly integrates '{major_miss}' to demonstrate practical, real-world execution."
    )
    
    # 2. Text layout / wording
    second_miss = missing_skills[1] if len(missing_skills) > 1 else major_miss
    suggestions.append(
        f"📝 Explicitly list any prior exposure, coursework, or theoretical knowledge of '{second_miss}' under a dedicated 'Technical Skills' grid on your resume."
    )
    
    # 3. Certification recommendation
    suggestions.append(
        "🎯 Reframe your past experiences to highlight transferable methodologies and system architectures rather than only listing tools."
    )
    
    # 4. Learning recommendations
    remaining_misses = ", ".join(missing_skills[2:5]) if len(missing_skills) > 2 else major_miss
    suggestions.append(
        f"📚 Explore formal certifications or intensive tutorials to rapidly gain foundational skills in: {remaining_misses}."
    )
    
    # 5. Global styling tip
    suggestions.append(
        "🚀 Reorganize your resume header to place your key project links, contact information, and target role title at the very top for visual impact."
    )
    
    # Tailored summary
    summary = (
        f"Your resume matches a solid portion of the required skills, but reveals gaps in critical areas, "
        f"most notably: {', '.join(missing_skills[:3])}. We highly recommend tailoring your existing job experience descriptions "
        f"and building custom project work to showcase familiarity with these key technical requirements."
    )
    
    return suggestions, summary
