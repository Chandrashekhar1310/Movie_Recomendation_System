import pickle
import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")
st.header("🎬 Movie Recommender System (Offline Version)")

# ----------------------------
# Load Data
# ----------------------------
movies = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies)

similarity = pickle.load(open('similarity.pkl', 'rb'))


# ----------------------------
# Fetch poster without API (Offline TMDB image base URL)
# ----------------------------
def fetch_poster(movie_id):
    movie_row = movies[movies['movie_id'] == movie_id]

    if movie_row.empty:
        return "https://via.placeholder.com/500x750?text=No+Poster"

    poster_path = movie_row.iloc[0].get("poster_path", None)

    if poster_path:
        return "https://image.tmdb.org/t/p/w500" + poster_path

    return "https://via.placeholder.com/500x750?text=No+Poster"


# ----------------------------
# Recommend Movies
# ----------------------------
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])),
                       reverse=True,
                       key=lambda x: x[1])

    recommended_names = []
    recommended_posters = []

    for i in distances[1:6]:  # top 5
        movie_id = movies.iloc[i[0]].movie_id
        recommended_names.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_names, recommended_posters


# ----------------------------
# UI
# ----------------------------
movie_list = movies['title'].values

selected_movie = st.selectbox(
    "🎥 Type or select a movie",
    movie_list
)

if st.button("Show Recommendations"):
    names, posters = recommend(selected_movie)

    cols = st.columns(5)

    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            st.image(poster)
