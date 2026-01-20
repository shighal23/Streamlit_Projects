import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = {
    "title":  [
        "Avatar",
        "Titanic",
        "The Dark Knight",
        "Inception",
        "Interstellar",
        "Avengers",
        "Iron Man",
        "Doctor Strange",
        "The Matrix",
        "John Wick",
    ],
    "genre": [
        "action adventure fantasy",
        "romance drama",
        "action crime drama",
        "action sci-fi thriller",
        "sci-fi drama space",
        "action superhero sci-fi",
        "action superhero",
        "fantasy superhero action",
        "sci-fi action",
        "action thriller crime",
    ]
}

df = pd.DataFrame(data)

vectorizer = CountVectorizer()
genre_matrix = vectorizer.fit_transform(df['genre'])


similarity = cosine_similarity(genre_matrix)

def recommend_movies(movie_name):
    movie_index = df[df['title'] == movie_name].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendations = []
    for i in movie_list:
        recommendations.append(df.iloc[i[0]].title)

    return recommendations

st.title("Movie Recommender System")

selected_movie = st.selectbox(
    "Select a movie you like:",
    df['title'].values
)

if st.button("Recommend Movies"):
    st.subheader("Recommended Movies:")
    results = recommend_movies(selected_movie)
    for movie in results:
        st.write(movie)
        
