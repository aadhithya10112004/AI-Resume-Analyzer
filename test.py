from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

resume = """
Python SQL Machine Learning Pandas
"""

job = """
Python SQL Machine Learning AWS
"""

vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform([resume, job])

similarity = cosine_similarity(vectors[0], vectors[1])

print("Match Score:", similarity[0][0] * 100)