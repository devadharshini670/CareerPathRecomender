
# RECOMMENDER ENGINE MODULE

from knowledge_base import knowledge_base
from rules_engine import rank_domains

def recommend_career(language, skills):
    ranking = rank_domains(knowledge_base, skills)

    best_role = ranking[0][0]
    best_description = knowledge_base[best_role]["description"]

    return best_role, best_description, ranking
