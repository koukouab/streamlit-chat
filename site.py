import streamlit as st
import pandas as pd
from streamlit_option_menu import option_menu

# -----------------------------------
# Configuration page
# -----------------------------------

st.set_page_config(
    page_title="Mon Application",
    layout="wide"
)

# -----------------------------------
# Lire le fichier CSV
# -----------------------------------

users = pd.read_csv("users.csv")

# -----------------------------------
# Session
# -----------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

# -----------------------------------
# PAGE LOGIN
# -----------------------------------

if st.session_state.logged_in is False:

    st.title("Page de connexion")

    username = st.text_input("Nom d'utilisateur")
    password = st.text_input("Mot de passe", type="password")

    if st.button("Connexion"):

        # Vérification utilisateur
        user = users[
            (users["name"] == username) &
            (users["password"] == password)
        ]

        # Si utilisateur trouvé
        if not user.empty:

            st.session_state.logged_in = True
            st.session_state.username = username

            st.rerun()

        # Sinon
        else:
            st.error("Nom utilisateur ou mot de passe incorrect")

# -----------------------------------
# SI CONNECTÉ
# -----------------------------------

else:

    # -----------------------------------
    # SIDEBAR
    # -----------------------------------

    st.sidebar.success(
        f"Bienvenue {st.session_state.username}"
    )

    # Bouton logout
    if st.sidebar.button("Déconnexion"):

        st.session_state.logged_in = False
        st.session_state.username = ""

        st.rerun()

    # Menu navigation
    with st.sidebar:
        page = option_menu(
        menu_title=None,
        options=["Accueil", "Les photos de mon chat"],
        icons=["house", "image"],
        default_index=0
    )

    # -----------------------------------
    # PAGE ACCUEIL
    # -----------------------------------

    if page == "Accueil":

        st.title("Bienvenue sur ma page")

        st.image(
            "https://constatamiableauto.com/wp-content/uploads/2022/02/Bienvenue-1140x436.png",
            width=800
        )

    # -----------------------------------
    # PAGE ALBUM PHOTO
    # -----------------------------------

    elif page == "Les photos de mon chat":

        st.title("Bienvenue dans l'album de mon chat 😺")

        # 3 colonnes
        col1, col2, col3 = st.columns(3)

        with col1:
            st.image(
                "https://images.unsplash.com/photo-1574158622682-e40e69881006",
                width=600
            )

        with col2:
            st.image(
                "https://images.unsplash.com/photo-1519052537078-e6302a4968d4",
                width=800
            )

        with col3:
            st.image(
                "https://images.unsplash.com/photo-1511044568932-338cba0ad803",
                width=800
            )