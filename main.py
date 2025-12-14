import streamlit as st
import pickle
import pandas as pd
import requests

movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)


def fetch_poster(movie_id):
    # Using the new API key provided by the user
    API_KEY = "a954e7f66c24f5a0b5f169b7b49921e4"

    # Constructing the API request URL
    response = requests.get(
        'https://api.themoviedb.org/3/movie/{}'.format(movie_id) + f'?api_key={API_KEY}&language=en-US')

    # Parsing the JSON response
    data = response.json()

    # Constructing the full poster URL
    return "https://image.tmdb.org/t/p/w500/" + data['poster_path']


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies = []
    movie_posters = []
    for k in movies_list:
        movie_id = movies.iloc[k[0]].movie_id
        recommended_movies.append(movies.iloc[k[0]].title)
        movie_posters.append(fetch_poster(movie_id))

    # Corrected return statement
    return recommended_movies, movie_posters


st.title('Movie Recommender System')
selected_movies_name = st.selectbox(
    "You want recommendations based on which movie?",
    movies['title'].values
)
if st.button("Recommend"):
    names, posters = recommend(selected_movies_name)
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.header(names[0])
        st.image(posters[0])
    with col2:
        st.header(names[1])
        st.image(posters[1])
    with col3:
        st.header(names[2])
        st.image(posters[2])
    with col4:
        st.header(names[3])
        st.image(posters[3])
    with col5:
        st.header(names[4])
        st.image(posters[4])