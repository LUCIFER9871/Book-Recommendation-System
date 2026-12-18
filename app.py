import joblib
import numpy as np
import streamlit as st

st.set_page_config(page_title="Book Recommender", page_icon="📚")

@st.cache_resource
def load():
    return joblib.load("book_recommender.joblib")

art = load()
titles, sim = art["titles"], art["similarity"]

st.title("📚 Book Recommender")
st.caption(f"Item-based collaborative filtering on the Book-Crossing dataset ({art['model']})")

book = st.selectbox("Pick a book you like", titles)
n = st.slider("Number of recommendations", 3, 10, 5)

if st.button("Recommend"):
    idx = titles.index(book)
    for rank, i in enumerate(np.argsort(-sim[idx])[:n], 1):
        st.write(f"**{rank}. {titles[i]}**  (similarity {sim[idx, i]:.2f})")
