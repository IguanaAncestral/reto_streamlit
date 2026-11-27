import firebase_admin
from firebase_admin import credentials, firestore

# Load Firebase credentials
cred = credentials.Certificate(
    ".firebase/serviceAccountKey.json"
)

# Initialize Firebase
firebase_admin.initialize_app(cred)

# Connect to Firestore
db = firestore.client()
# Create a test document
test_ref = db.collection("test_connection").document("test_001")

test_ref.set({
    "message": "Hello Firestore!",
    "status": "connected"
})

print("Test document created successfully!")
print("Successfully connected to Firebase!")