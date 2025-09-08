import streamlit as st
import pandas as pd
from io import BytesIO

st.title("📊 Extracteur de Variables Excel")

# Upload du fichier Excel
uploaded_file = st.file_uploader("Déposez un fichier Excel", type=["xlsx", "xls"])

if uploaded_file:
    # Lecture du fichier
    df = pd.read_excel(uploaded_file)

    st.subheader("Aperçu des données")
    st.dataframe(df.head())

    # Liste des colonnes
    colonnes = df.columns.tolist()

    st.subheader("Sélectionnez les variables à extraire")

    # On garde l'état des checkboxes dans session_state
    for col in colonnes:
        # if col not in st.session_state:
        #     st.session_state[col] = False
        st.checkbox(col, key=col)

    # Bouton pour générer le fichier Excel
    if st.button("📝 Générer le fichier Excel"):
        # On récupère les colonnes cochées seulement au clic
        colonnes_choisies = [col for col in colonnes if st.session_state[col]]

        if colonnes_choisies:
            df_filtre = df[colonnes_choisies]

            # Aperçu des données filtrées
            st.subheader("Aperçu des variables extraites")
            st.dataframe(df_filtre.head())

            # Génération du fichier Excel en mémoire
            output = BytesIO()
            with pd.ExcelWriter(output, engine="openpyxl") as writer:
                df_filtre.to_excel(writer, index=False, sheet_name="Extraction")
            output.seek(0)

            # Bouton de téléchargement
            st.download_button(
                label="📥 Télécharger le fichier filtré",
                data=output,
                file_name="extraction.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        else:
            st.warning("⚠️ Veuillez cocher au moins une variable avant de générer.")
