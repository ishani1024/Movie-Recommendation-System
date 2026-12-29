
import streamlit as st
import pickle
import requests

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

movies_list = pickle.load(open(os.path.join(BASE_DIR, 'movies.pkl'), 'rb'))

similarity = pickle.load(open(os.path.join(BASE_DIR, 'similarity.pkl'), 'rb'))

movie_names = movies_list['title'].values

st.set_page_config(layout="wide")
st.title('Movie Recommendation System')


def fetch_poster(movie_id):
    response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=654b8d8627ff2ba70662cee519b2f5e9&language=en-US'.format(movie_id))
    data=response.json()
    return "https://image.tmdb.org/t/p/w500/"+data['poster_path']
def recommend(movie):
    movie_index = movies_list[movies_list['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list_sorted = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list_sorted:
        movie_id = movies_list.iloc[i[0]].movie_id
        recommended_movies.append(movies_list.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies,recommended_movies_posters


selected_movie = st.selectbox(
    'Select a movie',
    movie_names
)

if st.button('Recommend'):
    names, posters = recommend(selected_movie)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.write(names[0])
        st.image(posters[0], width="stretch")

    with col2:
        st.write(names[1])
        st.image(posters[1], width="stretch")

    with col3:
        st.write(names[2])
        st.image(posters[2], width="stretch")

    with col4:
        st.write(names[3])
        st.image(posters[3], width="stretch")

    with col5:
        st.write(names[4])
        st.image(posters[4],width="stretch")