import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

PROMPT = """You are an expert career coach. Analyze this resume and return JSON:
{
  "overall_score": <0-100>,
  "skills": [{"name": "...", "level": "Beginner|Intermediate|Advanced|Expert", "score": <0-100>}],
  "strengths": ["..."],
  "weaknesses": ["..."],
  "suggestions": ["..."],
  "career_paths": [{"title": "...", "match": <0-100>, "description": "..."}],
  "summary": "2-3 sentence assessment"
}
Return ONLY valid JSON."""


def analyze_resume(resume_text):
    """Send resume to OpenAI and return structured analysis."""
    if not OPENAI_API_KEY:
        return {"error": True, "overall_score": 0, "skills": [], "strengths": [],
                "weaknesses": ["OpenAI API key not set."], "suggestions": ["Add OPENAI_API_KEY to .env"],
                "career_paths": [], "summary": "API key missing."}

    try:
        client = OpenAI(api_key=OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": PROMPT},
                {"role": "user", "content": f"Analyze this resume:\n\n{resume_text}"},
            ],
            temperature=0.4,
            max_tokens=2000,
        )

        text = response.choices[0].message.content.strip()
        # Strip markdown fences if present
        if text.startswith("```"):
            text = text.split("\n", 1)[1]
        if text.endswith("```"):
            text = text.rsplit("```", 1)[0]

        result = json.loads(text.strip())
        result["error"] = False
        return result

    except Exception as e:
        return {"error": True, "overall_score": 0, "skills": [], "strengths": [],
                "weaknesses": [str(e)], "suggestions": ["Try again."],
                "career_paths": [], "summary": f"Error: {e}"}
