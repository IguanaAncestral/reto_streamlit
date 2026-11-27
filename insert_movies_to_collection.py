
import firebase_admin
from firebase_admin import credentials, firestore

# 1. Connect to Firebase
cred = credentials.Certificate(
    ".firebase/serviceAccountKey.json"
)

firebase_admin.initialize_app(cred)
db = firestore.client()

# 2. Define the 20 movies
movies = [
    {
        "id": "tm84618",
        "name": "Taxi Driver",
        "genre": "Crime, Drama",
        "director": "Martin Scorsese",
        "company": "Bill/Phillips Productions"
    },
    {
        "id": "tm127384",
        "name": "Monty Python and the Holy Grail",
        "genre": "Comedy, Fantasy",
        "director": "Terry Gilliam, Terry Jones",
        "company": "Python (Monty) Pictures"
    },
    {
        "id": "tm70993",
        "name": "Life of Brian",
        "genre": "Comedy",
        "director": "Terry Jones",
        "company": "HandMade Films"
    },
    {
        "id": "tm190788",
        "name": "The Exorcist",
        "genre": "Horror",
        "director": "William Friedkin",
        "company": "Hoya Productions"
    },
    {
        "id": "tm14873",
        "name": "Dirty Harry",
        "genre": "Thriller, Crime, Action",
        "director": "Don Siegel",
        "company": "The Malpaso Company"
    },
    {
        "id": "tm185072",
        "name": "My Fair Lady",
        "genre": "Drama, Music, Romance, Family",
        "director": "George Cukor",
        "company": "Warner Bros. Pictures"
    },
    {
        "id": "tm98978",
        "name": "The Blue Lagoon",
        "genre": "Romance, Drama",
        "director": "Randal Kleiser",
        "company": "Columbia Pictures"
    },
    {
        "id": "tm119281",
        "name": "Bonnie and Clyde",
        "genre": "Drama, Crime, Action",
        "director": "Arthur Penn",
        "company": "Tatira-Hiller Productions"
    },
    {
        "id": "tm67378",
        "name": "The Professionals",
        "genre": "Western, Action, European",
        "director": "Richard Brooks",
        "company": "Pax Enterprises"
    },
    {
        "id": "tm44204",
        "name": "The Guns of Navarone",
        "genre": "War, Action, Drama",
        "director": "J. Lee Thompson",
        "company": "Columbia Pictures"
    },
    {
        "id": "tm69778",
        "name": "Lupin the Third: The Castle of Cagliostro",
        "genre": "Comedy, Animation, Action, Fantasy, Family",
        "director": "Hayao Miyazaki",
        "company": "Tokyo Movie Shinsha"
    },
    {
        "id": "tm69997",
        "name": "Richard Pryor: Live in Concert",
        "genre": "Comedy, Documentation",
        "director": "Jeff Margolis",
        "company": "Special Event Entertainment"
    },
    {
        "id": "tm96649",
        "name": "The Long Riders",
        "genre": "Western, Crime",
        "director": "Walter Hill",
        "company": "Huka Films"
    },
    {
        "id": "tm16479",
        "name": "White Christmas",
        "genre": "Romance, Comedy, Music",
        "director": "Michael Curtiz",
        "company": "Paramount Pictures"
    },
    {
        "id": "tm135083",
        "name": "Cairo Station",
        "genre": "Drama, Crime, Comedy",
        "director": "Youssef Chahine",
        "company": "Gabriel Talhami (production)"
    },
    {
        "id": "tm14491",
        "name": "The Queen",
        "genre": "Documentation",
        "director": "Frank Simon",
        "company": "Vineyard Films"
    },
    {
        "id": "tm89386",
        "name": "Hitler: A Career",
        "genre": "Documentation, History, European",
        "director": "Joachim Fest, Christian Herrendoerfer",
        "company": "Interart"
    },
    {
        "id": "tm156453",
        "name": "FTA",
        "genre": "Comedy, Documentation, Music",
        "director": "Francine Parker",
        "company": "Duque Films"
    },
    {
        "id": "tm27298",
        "name": "Saladin the Victorious",
        "genre": "Drama, War, Action, History, Romance",
        "director": "Youssef Chahine",
        "company": "Lotus Films"
    },
    {
        "id": "tm356209",
        "name": "Singapore",
        "genre": "Drama, Thriller, Crime",
        "director": "Shakti Samanta",
        "company": "Eagle Films"
    }
]

# 3. Create a batch
batch = db.batch()

# 4. Add documents to the movies collection
movies_ref = db.collection("movies")

for movie in movies:
    movie_id = movie["id"]

    # Remove the ID from the document fields
    data = {
        key: value
        for key, value in movie.items()
        if key != "id"
    }

    doc_ref = movies_ref.document(movie_id)
    batch.set(doc_ref, data)

# 5. Commit the batch
batch.commit()

print(f"{len(movies)} movies inserted successfully!")
