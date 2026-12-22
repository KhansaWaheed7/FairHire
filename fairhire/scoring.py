def calculate_score(profile, required_skills, min_experience):
    candidate_skills = {s.strip().lower() for s in profile.get("skills", [])}
    required = {s.strip().lower() for s in required_skills if s.strip()}
    if required:
        skill_ratio = len(candidate_skills.intersection(required)) / len(required)
    else:
        skill_ratio = 1.0

    if min_experience <= 0:
        experience_ratio = 1.0
    else:
        experience_ratio = min(float(profile.get("experience_years", 0)) / min_experience, 1.0)

    # Transparent rubric: 70% documented required skills, 30% experience.
    score = (skill_ratio * 70) + (experience_ratio * 30)
    return round(score, 1), {
        "skill_match_percent": round(skill_ratio * 100, 1),
        "experience_match_percent": round(experience_ratio * 100, 1),
        "weights": {"skills": 70, "experience": 30}
    }
