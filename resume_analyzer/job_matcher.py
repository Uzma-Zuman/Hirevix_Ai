def calculate_match(
    resume_skills,
    job_skills
):

    resume_set = set(
        skill.strip().lower()
        for skill in resume_skills.split(",")
        if skill.strip()
    )

    job_set = set(
        skill.strip().lower()
        for skill in job_skills.split(",")
        if skill.strip()
    )

    if not job_set:
        return 0

    matched = len(
        resume_set.intersection(job_set)
    )

    return int(
        (matched / len(job_set)) * 100
    )