# Book Recommender System 📚

Item-based collaborative filtering book recommender built on the Book-Crossing dataset, with a Streamlit app. Pick a book and get similar books.



**Live demo:[** Open appp](https://book-recommendation-system-az9qzgrnba3anvpdu3a2rx.streamlit.app/)

## Features 🚀

- Cleans 1.15M ratings, using only explicit ratings (1 to 10)
- Filters to active users and popular books, builds a sparse user-book matrix
- Per-user mean-centering and cosine similarity
- Compares Item KNN, SVD + cosine and a popularity baseline
- Evaluated with leave-one-out Hit Rate@10
- Typo-tolerant title search and a Streamlit app

## Results 📊

| Model | Hit Rate@10 |
|---|---|
| Popularity baseline | 8.0% |
| **Item KNN (cosine)** | **13.9%** |
| SVD + cosine | 9.8% |

Leave-one-out evaluation on 836 users: one liked book (rating 7 or higher) is hidden per user, and a hit means it appears in the top 10 recommendations. Item KNN is about 1.7x better than the popularity baseline.

## Run it

```bash
pip install -r requirements.txt
```

1. Download the Book-Crossing CSVs (`BX-Books.csv`, `BX-Book-Ratings.csv`) into this folder.
2. Run all cells in `Book_recommender_system_updated.ipynb`. This creates `book_recommender.joblib`.
3. Start the app: `streamlit run app.py`

## Tech Stack 🛠

Python, Pandas, NumPy, SciPy, Scikit-learn, Matplotlib, Streamlit

## Author

Shantanu Kumar Sharma | [LinkedIn](https://linkedin.com/in/shantanu-kr-sharma-153940383) | [GitHub](https://github.com/LUCIFER9871)
