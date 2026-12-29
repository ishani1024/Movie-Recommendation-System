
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

    for name, poster in zip(names, posters):

        st.markdown(
            f"""
            <div style="
                display: flex;
                align-items: center;
                gap: 20px;
                margin-bottom: 25px;
                padding: 10px;
            ">
                <img src="{poster}" style="
                    width: 100px;
                    height: 145px;
                    object-fit: cover;
                    border-radius: 8px;
                    flex-shrink: 0;
                ">
                <div style="
                    font-size: 22px;
                    font-weight: 600;
                ">
                    {name}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.divider()

