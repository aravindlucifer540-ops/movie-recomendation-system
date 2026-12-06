
import streamlit as st
import pickle

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# Load trained data
movies = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

st.title("🎬 Movie Recommendation System")
st.write("Discover movies similar to the ones you love!")

def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    return [movies.iloc[i[0]].title for i in movie_list]

selected_movie = st.selectbox(
    "Select a movie",
    movies["title"].values
)

if st.button("Recommend Movies"):
    recommendations = recommend(selected_movie)

    st.subheader("✨ Recommended Movies")

    for i, movie in enumerate(recommendations, 1):
        st.write(f"{i}. 🎥 {movie}")
