def match_resume(resume, jd):
    return f"""Act as a Tech Recruiter. Compare Resume & JD:
Resume: {resume}
JD: {jd}
Output strictly in JSON: {{"match_score": int, "missing_skills": list, "tip": str}}"""

print(match_resume("Python, Prompting, AI/ML student", "AI Intern: Python & Prompt Design"))