
# RULE ENGINE MODULE

def score_domain(user_skills, required_skills):
    """
    Returns weighted score:
    - Direct matches = +1
    - Strong matches (exact core skills) = +2
    """
    score = 0

    for skill in user_skills:
        if skill in required_skills:
            # weight important skills slightly higher
            score += 2 if required_skills.index(skill) < 3 else 1

    return score


def rank_domains(knowledge_base, user_skills):
    """
    Ranks all domains based on match score.
    Only meaningful roles appear at the top.
    """
    ranking = {}

    for role, data in knowledge_base.items():
        ranking[role] = score_domain(user_skills, data["skills"])

    sorted_ranking = sorted(ranking.items(), key=lambda x: x[1], reverse=True)
    return sorted_ranking
