import json
import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore

# Inicializar Firebase
if not firebase_admin._apps:
    firebase_credentials = json.loads(st.secrets["textkey"])
    cred = credentials.Certificate(firebase_credentials)
    firebase_admin.initialize_app(cred)

# Conectar con Firestore
db = firestore.client()
