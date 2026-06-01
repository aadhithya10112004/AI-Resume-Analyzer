import streamlit as st
import sqlite3
import PyPDF2

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from database import (
    create_table,
    save_result,
    get_all_results
)

# -----------------------------
# DATABASE INIT
# -----------------------------
create_table()

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# SKILLS
# -----------------------------
SKILLS = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "pandas",
    "numpy",
    "tensorflow",
    "pytorch",
    "aws",
    "docker",
    "git",
    "scikit-learn",
    "data science",
    "power bi",
    "excel",
    "tableau"
]

# -----------------------------
# PDF PARSER
# -----------------------------
def extract_text(pdf_file):

    text = ""

    reader = PyPDF2.PdfReader(pdf_file)

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text

# -----------------------------
# NAME EXTRACTION
# -----------------------------
def extract_candidate_name(resume_text):

    lines = resume_text.split("\n")

    for line in lines:

        line = line.strip()

        if len(line) > 2:
            return line

    return "Unknown Candidate"

# -----------------------------
# MATCH SCORE
# -----------------------------
def calculate_match(resume_text, job_description):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    similarity = cosine_similarity(
        vectors[0],
        vectors[1]
    )

    return round(
        similarity[0][0] * 100,
        2
    )

# -----------------------------
# MISSING SKILLS
# -----------------------------
def find_missing_skills(
    resume_text,
    job_description
):

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    missing = []

    for skill in SKILLS:

        if (
            skill in job_description
            and skill not in resume_text
        ):
            missing.append(skill)

    return missing

# -----------------------------
# UI
# -----------------------------
st.title(
    "📄 AI Resume Analyzer & Job Matcher"
)

st.markdown("""
Upload a resume and compare it
against a job description using
NLP and Machine Learning.
""")

st.divider()

uploaded_resume = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description Here",
    height=200
)

if st.button("🚀 Analyze Resume"):

    if uploaded_resume and job_description:

        resume_text = extract_text(
            uploaded_resume
        )

        candidate_name = (
            extract_candidate_name(
                resume_text
            )
        )

        score = calculate_match(
            resume_text,
            job_description
        )

        missing_skills = (
            find_missing_skills(
                resume_text,
                job_description
            )
        )

        # SAVE TO DATABASE
        save_result(
            candidate_name,
            score,
            missing_skills
        )

        st.success(
            "Analysis Completed Successfully"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Match Score",
                f"{score}%"
            )

        with col2:
            st.metric(
                "Missing Skills Count",
                len(missing_skills)
            )

        st.subheader(
            "👤 Candidate Information"
        )

        st.write(
            f"**Candidate Name:** {candidate_name}"
        )

        st.subheader(
            "📊 Match Result"
        )

        if score >= 80:
            st.success(
                "Excellent Match"
            )

        elif score >= 60:
            st.warning(
                "Good Match"
            )

        else:
            st.error(
                "Low Match"
            )

        st.subheader(
            "🛠 Missing Skills"
        )

        if missing_skills:

            for skill in missing_skills:
                st.write(
                    f"• {skill}"
                )

        else:
            st.success(
                "No Missing Skills Found"
            )

# -----------------------------
# HISTORY
# -----------------------------
st.divider()

st.subheader(
    "📋 Analysis History"
)

results = get_all_results()

if results:

    for row in results:

        st.write(
            f"👤 {row[0]} | "
            f"🎯 {row[1]}% | "
            f"🛠 {row[2]}"
        )

else:

    st.info(
        "No analysis records found."
    )