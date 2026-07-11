import streamlit as st
import requests
import os
import re

# Configuration de la page
st.set_page_config(page_title="Espace Recruteur", layout="wide")

# CSS Personnalisé Premium
st.markdown("""
    <style>
        .title-recruiter {
            color: #34c759;
            font-weight: 700;
        }
        .candidate-card {
            background-color: #ffffff;
            padding: 1.5rem;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.06);
            border-left: 5px solid #34c759;
            margin-bottom: 1.5rem;
        }
        .highlight {
            background-color: #ffeb3b;
            color: #000000;
            padding: 0 4px;
            border-radius: 3px;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

# URL de l'API Backend
API_URL = os.getenv("API_URL", "http://localhost:8000")

# Dictionnaire de correspondance des départements
DEPARTMENTS_MAP = {
    "Tous": "Tous",
    "IT": "IT (Informatique / Technologies de l'Information)",
    "PDR": "PDR (Production / Recherche & Développement)",
    "LT": "LT (Logistique & Transport)",
    "CM": "CM (Commerce & Marketing)",
    "FC": "FC (Finance & Comptabilité)",
    "HR": "HR (Ressources Humaines)",
    "Other": "Other (Autre)"
}

st.markdown('<h1 class="title-recruiter">Espace Recruteur</h1>', unsafe_allow_html=True)
st.write("Filtrez les candidats par profil et département, puis recherchez et classez-les par compétences requises.")

st.write("---")

# Zone de recherche en colonnes
col1, col2, col3 = st.columns(3)

with col1:
    department_display = st.selectbox(
        "Département",
        options=list(DEPARTMENTS_MAP.values())
    )
    # Récupérer la clé associée au département choisi
    department = [k for k, v in DEPARTMENTS_MAP.items() if v == department_display][0]

with col2:
    profile = st.selectbox(
        "Profil recherché",
        options=["Tous", "Intern Observation", "Intern PFA", "Intern PFE", "Employee"]
    )

with col3:
    skills_input = st.text_input(
        "Compétences requises (Séparées par des virgules)",
        placeholder="Ex: python, SQL, machine learning"
    )

st.write("")

# Bouton de recherche
search_clicked = st.button("Lancer la recherche intelligente", use_container_width=True)

# Gérer la requête
if search_clicked or "search_results" in st.session_state:
    if search_clicked:
        # Préparation des paramètres de requête
        params = {}
        if department != "Tous":
            params["department"] = department
        if profile != "Tous":
            params["profil"] = profile
        if skills_input:
            params["skills"] = skills_input

        with st.spinner("Recherche et scoring des candidats en cours..."):
            try:
                response = requests.get(f"{API_URL}/api/candidates", params=params)
                if response.status_code == 200:
                    st.session_state["search_results"] = response.json()
                    st.session_state["skills_searched"] = skills_input
                else:
                    st.error(f"Erreur backend : {response.json().get('detail')}")
            except Exception as e:
                st.error(f"Impossible de se connecter au serveur backend : {e}")

    # Affichage des résultats
    candidates = st.session_state.get("search_results", [])
    skills_searched = st.session_state.get("skills_searched", "")
    
    if not candidates:
        st.warning("Aucun candidat ne correspond à vos critères de recherche.")
    else:
        st.success(f"{len(candidates)} candidat(s) trouvé(s) !")
        
        # Division de l'affichage : Tableau à gauche, détails et CV à droite
        res_col1, res_col2 = st.columns([3, 2])
        
        with res_col1:
            st.write("### Liste des Profils Classés")
            
            # Formater les données pour l'affichage en table
            table_data = []
            for i, cand in enumerate(candidates):
                dept_name = DEPARTMENTS_MAP.get(cand["department"].upper(), cand["department"].upper())
                row = {
                    "Rang": i + 1,
                    "Nom": cand["name"],
                    "Département": dept_name,
                    "Profil": cand["profil"].title(),
                    "Email": cand["mail"] or "Non renseigné",
                    "Téléphone": cand["phone"] or "Non renseigné",
                }
                if "match_score" in cand:
                    row["Score de Matching"] = cand["match_score"]
                table_data.append(row)
                
            st.dataframe(table_data, use_container_width=True, hide_index=True)
            
        with res_col2:
            st.write("### Fiche Candidat et CV")
            
            # Selectbox pour choisir le candidat à inspecter en détail
            candidate_names = [cand["name"] for cand in candidates]
            selected_name = st.selectbox("Sélectionner un candidat pour voir sa fiche", options=candidate_names)
            
            # Trouver l'objet candidat correspondant
            selected_candidate = next(cand for cand in candidates if cand["name"] == selected_name)
            
            # Nom complet du département pour la fiche
            dept_fullname = DEPARTMENTS_MAP.get(selected_candidate["department"].upper(), selected_candidate["department"].upper())
            
            # Rendre la fiche détaillée
            st.markdown(f"""
                <div class="candidate-card">
                    <h3 style="margin-top:0; color:#1d1d1f;">{selected_candidate["name"]}</h3>
                    <p><b>Email :</b> {selected_candidate["mail"] or 'Non renseigné'}</p>
                    <p><b>Téléphone :</b> {selected_candidate["phone"] or 'Non renseigné'}</p>
                    <p><b>Département :</b> {dept_fullname}</p>
                    <p><b>Profil :</b> {selected_candidate["profil"].title()}</p>
                    {"<p><b>Score de pertinence :</b> <span style='color:#34c759; font-weight:bold;'>" + str(selected_candidate["match_score"]) + " occurrence(s)</span></p>" if "match_score" in selected_candidate else ""}
                </div>
            """, unsafe_allow_html=True)
            
            # Bouton pour ouvrir le CV en PDF
            cv_url = f"{API_URL}/api/cv?path={selected_candidate['cv_path']}"
            st.link_button("Visualiser le CV PDF d'origine", cv_url, use_container_width=True)
            
            st.write("")
            
            # Affichage du texte du CV avec les mots clés surlignés
            with st.expander("Contenu textuel et Surlignage des Mots-clés"):
                text_content = selected_candidate["cv_text"]
                
                # Fonction de surlignage des mots clés
                if skills_searched:
                    skills_list = [s.strip() for s in skills_searched.split(",") if s.strip()]
                    for skill in skills_list:
                        # Remplacement insensible à la casse
                        pattern = re.compile(rf"\b({re.escape(skill)})\b", re.IGNORECASE)
                        text_content = pattern.sub(r'<span class="highlight">\1</span>', text_content)
                
                st.markdown(f"""
                    <div style="background-color:#f5f5f7; padding:1rem; border-radius:8px; font-family:monospace; white-space:pre-wrap; font-size:0.9rem;">
                        {text_content}
                    </div>
                """, unsafe_allow_html=True)
else:
    st.info("Sélectionnez vos critères dans le menu et lancez la recherche.")
