import json
from groq import Groq
from flask import current_app


def analyze_resume(resume_text, job_description):
    prompt = f"""
   You are an expert technical recruiter and career coach.

   Analyze the resume against the job description below.
   Respond ONLY with a valid JSON object — no explanation, no markdown, no backticks.
   Use exactly this structure:
   {{
     "match_score": <integer 0-100>,
     "matching_skills": [<list of strings>],
     "missing_skills": [<list of strings>],
     "suggestions": [<list of strings, max 5>],
     "candidate_summary": "<2-3 sentence summary of the candidate>"
   }}

   JOB DESCRIPTION:
   {job_description}

   RESUME:
   {resume_text}
   """

    try:
        client = Groq(api_key=current_app.config['GROQ_API_KEY'])
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        raw = response.choices[0].message.content.strip()

        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]

        result = json.loads(raw)
        # print("=== PARSED RESULT ===", result)  # DEBUG
        return result, None

    except json.decoder.JSONDecodeError as e:
        # print("=== JSON ERROR ===", e)  # DEBUG
        return None, "AI returned an unexpected response. Please try again."

    except Exception as e:
        # print("=== EXCEPTION ===", type(e), e)  # DEBUG
        return None, "An unexpected error occurred. Please try again."
