
import pandas as pd
from firebase_connection import db


def get_movies():

    # Read all documents from Firestore
    movies_ref = db.collection("movies")
    documents = movies_ref.stream()

    # Store documents in a list
    movies_list = []

    for document in documents:

        movie = document.to_dict()

        # Include Firestore document ID
        movie["id"] = document.id

        movies_list.append(movie)

    # Convert list into a DataFrame
    movies_df = pd.DataFrame(movies_list)

    return movies_df
