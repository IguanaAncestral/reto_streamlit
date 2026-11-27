import streamlit as st
import pandas as pd
from movies_data_from_firebase import get_movies
from firebase_connection import db
import psycopg2

# Load base dataset
movies_df = get_movies()
movies_df = movies_df[["name", "director", "genre", "company"]]
st.title("Netflix Movies Dashboard")

#st.write("Movies dataset:")
#st.dataframe(movies_df)

#Checkbox to show complete dataset
sidebar = st.sidebar
agree = sidebar.checkbox("Mostrar todas las peliculas")
if agree:
    st.header("Todas las peliculas:")
    st.dataframe(movies_df)

#Searchbar for movies
title_name = sidebar.text_input("Buscar por titulo:")
if title_name:
    filterbytitle = movies_df[movies_df["name"].str.contains(title_name, case=False, na=False)]
    st.header("Resultado de busqueda por titulo:")
    st.dataframe(filterbytitle)

#Filter by director
def filter_by_director(director):
    filterbydirector = movies_df[movies_df["director"] == director]
    return filterbydirector

director_name = sidebar.selectbox("Seleccionar director:", movies_df["director"].unique())
if sidebar.button("Buscar director"):
    director_movies = filter_by_director(director_name)
    st.header(f"Peliculas dirigidas por {director_name}")
    st.write(f"Total peliculas encontradas: {len(director_movies)}")
    st.dataframe(director_movies)

#Insert new movie
sidebar.header("Agregue nueva pelicula")

with sidebar.form("Formulario pelicula"):
    add_title = st.text_input("Nombre pelicula")
    add_director = st.text_input("Nombre director(es)")
    add_genre = st.text_input("Tipo de genero")
    add_company = st.text_input("Nombre compañia")

    submit_movie = st.form_submit_button("Agregar pelicula", use_container_width=True)

    if submit_movie:

        # Validate that all fields have information
        if all([add_title.strip(), add_director.strip(),
                add_genre.strip(), add_company.strip()]):

            new_movie = {
                "name": add_title.strip(),
                "director": add_director.strip(),
                "genre": add_genre.strip(),
                "company": add_company.strip()
            }

            # Insert movie into Firestore
            db.collection("movies").add(new_movie)

            st.success("¡Pelicula agregada correctamente!")

        else:
            st.error("Todos los campos son obligatorios.")


# Guestbook - PostgreSQL
sidebar.header("Libro de visitas")

with sidebar.form("Formulario visitas"):

    guest_email = st.text_input("Email:")
    guest_comment = st.text_area("Comentario:")

    submit_comment = st.form_submit_button(
        "Enviar comentario",
        use_container_width=True
    )

    if submit_comment:

        # Validate required fields
        if guest_email.strip() and guest_comment.strip():

            try:
                # Connect to PostgreSQL
                conn = psycopg2.connect(
                    st.secrets["DATABASE_URL"]
                )

                # Insert visitor information
                with conn.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO people (email, comment)
                        VALUES (%s, %s)
                        """,
                        (guest_email.strip(), guest_comment.strip())
                    )

                conn.commit()
                conn.close()

                st.success("¡Comentario registrado correctamente!")

            except Exception as e:
                st.error(f"Error al guardar el comentario: {e}")

        else:
            st.error("Todos los campos son obligatorios.")



# Display guestbook comments
sidebar.header("Comentarios de visitantes")

if sidebar.button("Mostrar comentarios"):

    try:
        conn = psycopg2.connect(
            st.secrets["DATABASE_URL"]
        )

        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT email, comment FROM people;"
            )
            comments = cursor.fetchall()

        conn.close()

        if comments:
            sidebar.subheader("Comentarios registrados:")

            for i, (email, comment) in enumerate(comments, start=1):
                sidebar.write(
                    f"{i}.- {comment} | {email}"
                )

        else:
            sidebar.info("Todavia no hay comentarios registrados.")

    except Exception as e:
        sidebar.error(f"Error al consultar los comentarios: {e}")
