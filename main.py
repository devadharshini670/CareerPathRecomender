import streamlit as st
from recommender import recommend_career
from knowledge_base import knowledge_base

# Page configuration

st.set_page_config(page_title="AI-Powered Career Path Expert System", layout="wide")

# PROJECT LOGO (CENTERED)

st.markdown(
    """
    <div style="text-align:center; margin-top: 10px;">
        <img src="https://cdn-icons-png.flaticon.com/512/4712/4712100.png" width="130">
    </div>
    """,
    unsafe_allow_html=True
)

# TITLE (CENTERED)

st.markdown(
    """
    <h1 style="text-align:center; margin-top: 5px;">
        🎓 AI-Powered Career Path Expert System
    </h1>
    <h2 style="text-align:center; margin-top: 5px;">
        with Skill Matching and Ranking
    </h2>
    <p style="text-align:center; font-size:16px; color:#666;">
        A Knowledge Engineering Project using Rule-Based Expert System Design
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")  # spacing

# Prepare dynamic skill list

all_skills = sorted({skill for r in knowledge_base.values() for skill in r["skills"]})
languages = ["Python", "Java", "C", "C++", "JavaScript", "Go", "R", "Swift", "Kotlin"]

# Programming Language Selection (CENTERED)

st.markdown("<h2 style='text-align:center;'>1️⃣   Select Programming Language</h2>", unsafe_allow_html=True)
lang_col = st.columns([2, 1, 2])
with lang_col[1]:
    selected_language = st.selectbox(
        "Select your primary programming language:",
        languages,
        label_visibility="collapsed"
    )

# Skills Selection (CENTERED)

st.markdown("<h2 style='text-align:center;'>2️⃣   Select Your Skills</h2>", unsafe_allow_html=True)
skill_col = st.columns([2, 1, 2])
with skill_col[1]:
    selected_skills = st.multiselect(
        "Select your skills:",
        all_skills,
        label_visibility="collapsed"
    )

st.divider()

# Recommendation Button (CENTERED)

center_button = st.columns([3, 1, 3])
with center_button[1]:
    clicked = st.button("🔍 Generate Career Recommendation", use_container_width=True)

# Recommendation Logic

if clicked:
    if not selected_skills:
        st.markdown(
    """
    <div style='text-align:center; margin-top:20px;'>
        <div style='display:inline-block; padding:12px 20px; 
                    background-color:#f44336; color:white; 
                    border-radius:5px; font-weight:600;
                    box-shadow: 0px 2px 4px rgba(0,0,0,0.2);'>
            ⚠ Please select at least one skill to continue.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
    else:
        best_role, description, ranking = recommend_career(selected_language, selected_skills)

        # ---- BEST ROLE (CENTERED) ----
        st.markdown(
            f"""
            <div style='text-align:center; margin-top:20px;'>
                <h2>🎯 Best Career Path: {best_role}</h2>
                <p style='font-size:16px; color:#333;'>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ---- RANKING (CENTERED) ----
        st.markdown("<h3 style='text-align:center; margin-top:20px;'>📊 Matching Score for Each Career Path</h3>", unsafe_allow_html=True)

        # Prepare centered HTML for ranking
        ranking_html = "<div style='text-align:center;'>"
        for role, score in ranking:
            if score > 0:
                ranking_html += f"<p><b>{role}</b> → {score} matching points</p>"
        ranking_html += "</div>"

        st.markdown(ranking_html, unsafe_allow_html=True)
