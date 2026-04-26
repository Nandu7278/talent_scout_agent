import pandas as pd

# Load candidates
def load_candidates():
    return pd.read_csv("candidates.csv")


# 🧠 Step 1: Extract skills
def extract_skills(jd):

    keywords = [
        "python","sql","machine learning","deep learning",
        "react","java","node.js","tensorflow",
        "django","api","data analysis","spring",
        "hibernate","mongodb","express","html","css"
    ]

    jd = jd.lower()

    return [k for k in keywords if k in jd]


# 🧠 Step 2: Match evaluation
def evaluate_candidate(jd_skills, candidate):

    candidate_skills = candidate["skills"]
    skills = [s.strip().lower() for s in candidate_skills.split(",")]

    matched = [s for s in skills if s in jd_skills]
    missing = [s for s in jd_skills if s not in skills]

    score = (len(matched) / len(jd_skills)) * 100 if jd_skills else 0

    explanation = f"Matched: {matched} | Missing: {missing}"

    return {
        "match_score": round(score, 2),
        "explanation": explanation
    }


# 🧠 Step 3: Engagement agent
def engage_candidate(candidate, jd_skills):

    candidate_skills = candidate["skills"]
    skills = [s.strip().lower() for s in candidate_skills.split(",")]

    match_count = len([s for s in skills if s in jd_skills])

    if match_count >= 2:
        return {
            "interest": "yes",
            "salary": candidate["expected_salary"],
            "availability": candidate["availability"],
            "reason": "Strong match"
        }

    elif match_count == 1:
        return {
            "interest": "yes",
            "salary": candidate["expected_salary"],
            "availability": "no",
            "reason": "Partial match"
        }

    else:
        return {
            "interest": "no",
            "salary": candidate["expected_salary"],
            "availability": "no",
            "reason": "Low match"
        }


# 🧠 Step 4: Interest score
def calculate_interest_score(response):

    score = 0

    if response["interest"] == "yes":
        score += 50
    if response["availability"] == "yes":
        score += 30
    if response["salary"]:
        score += 20

    return score


# 🚀 UNIQUE FEATURE: Feedback
def generate_feedback(jd_skills, candidate):

    candidate_skills = [s.strip().lower() for s in candidate["skills"].split(",")]

    missing = [s for s in jd_skills if s not in candidate_skills]

    if len(missing) == 0:
        return {
            "status": "Strong Fit",
            "message": "Candidate is highly suitable for this role."
        }

    elif len(missing) <= 2:
        return {
            "status": "Moderate Fit",
            "message": f"Candidate is missing some skills: {missing}"
        }

    else:
        return {
            "status": "Low Fit",
            "message": f"Candidate lacks key skills: {missing}"
        }