from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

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
    "scikit-learn"
]

def calculate_match(resume_text, job_description):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    similarity = cosine_similarity(
        vectors[0],
        vectors[1]
    )

    score = similarity[0][0] * 100

    return round(score, 2)


def find_missing_skills(resume_text, job_description):

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    missing = []

    for skill in SKILLS:

        if skill in job_description and skill not in resume_text:
            missing.append(skill)

    return missing