
import streamlit as st
import pickle
import requests
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

movies_list = pickle.load(open(os.path.join(BASE_DIR, 'movies.pkl'), 'rb'))

similarity = pickle.load(open(os.path.join(BASE_DIR, 'similarity.pkl'), 'rb'))

movie_names = movies_list['title'].values

st.set_page_config(layout="wide")

with open(os.path.join(BASE_DIR, 'style.css')) as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.title('Movie Recommendation System')


def fetch_poster(movie_id):
    try:
        response = requests.get(
            'https://api.themoviedb.org/3/movie/{}?api_key=654b8d8627ff2ba70662cee519b2f5e9&language=en-US'.format(movie_id),
            timeout=15
        )
        response.raise_for_status()
        data = response.json()

        if data.get('poster_path'):
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']

        return ""

    except requests.exceptions.RequestException:
        return ""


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

    return recommended_movies, recommended_movies_posters


selected_movie = st.selectbox(
    'Select a movie',
    movie_names
)


if st.button('Recommend'):

    names, posters = recommend(selected_movie)

    movie_html = '<div class="movie-container">'

    for name, poster in zip(names, posters):

        movie_html += f'''
            <div class="movie-card">
                <img src="{poster}" alt="{name}">
                <h3>{name}</h3>
            </div>
        '''

    movie_html += '</div>'

    st.html(movie_html)