
import pandas as pd
import ast
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("tmdb_5000_movies.csv")

# Select required columns
movies = movies[['id', 'title', 'overview', 'genres', 'keywords']]

# Convert genres and keywords from text into lists
def convert(text):
    try:
        data = ast.literal_eval(text)
        return [item['name'] for item in data]
    except:
        return []

movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)

# Handle missing descriptions
movies['overview'] = movies['overview'].fillna('')

# Combine movie information
movies['tags'] = (
    movies['overview'] + ' ' +
    movies['genres'].apply(lambda x: ' '.join(x)) + ' ' +
    movies['keywords'].apply(lambda x: ' '.join(x))
)

# Create TF-IDF vectors
tfidf = TfidfVectorizer(stop_words='english', max_features=5000)

vectors = tfidf.fit_transform(movies['tags'])

# Calculate cosine similarity
similarity = cosine_similarity(vectors)

# Save model data
pickle.dump(movies, open('movies.pkl', 'wb'))
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("Movie recommendation model trained successfully!")
