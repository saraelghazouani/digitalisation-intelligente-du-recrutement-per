import streamlit as st
import requests
import os

# Configuration de la page
st.set_page_config(page_title="Espace Candidat", layout="wide")

# CSS Personnalisé
st.markdown("""
    <style>
        .title-candidat {
            color: #0071e3;
            font-weight: 700;
        }
        .prediction-card {
            background-color: #f5f5f7;
            padding: 1.5rem;
            border-radius: 10px;
            border: 1px solid #d2d2d7;
            margin-top: 1.5rem;
        }
    </style>
""", unsafe_allow_html=True)

# URL de l'API Backend
API_URL = os.getenv("API_URL", "http://localhost:8000")

st.markdown('<h1 class="title-candidat">Espace Candidat</h1>', unsafe_allow_html=True)
st.write("Déposez votre CV au format PDF et complétez vos coordonnées. Notre intelligence artificielle s'occupe du reste !")

st.write("---")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Informations Personnelles")
    name = st.text_input("Nom Complet *", placeholder="Ex: Jean Dupont")
    email = st.text_input("Adresse Email *", placeholder="Ex: jean.dupont@example.com")
    phone = st.text_input("Numéro de Téléphone", placeholder="Ex: +212 600 000 000")

    st.write("")
    st.subheader("Dépôt du CV")
    uploaded_file = st.file_uploader("Sélectionnez votre CV (Format PDF uniquement) *", type=["pdf"])

with col2:
    st.subheader("Analyse en Temps Réel")
    
    if uploaded_file is not None and name and email:
        st.info("Fichier chargé. Cliquez sur le bouton ci-dessous pour lancer l'analyse IA et soumettre votre candidature.")
        
        if st.button("Soumettre et Classer ma Candidature", use_container_width=True):
            with st.spinner("Analyse du CV en cours (Extraction NLP & classification ML)..."):
                try:
                    # Étape 1 : Appel à l'API de prédiction
                    # Re-positionner le fichier au début
                    uploaded_file.seek(0)
                    files = {"file": (uploaded_file.name, uploaded_file.read(), "application/pdf")}
                    
                    predict_response = requests.post(f"{API_URL}/api/predict", files=files)
                    
                    if predict_response.status_code == 200:
                        prediction_data = predict_response.json()
                        pred_profile = prediction_data["predicted_profile"]
                        pred_department = prediction_data["predicted_department"]
                        anonymized_text = prediction_data["anonymized_text"]
                        
                        # Étape 2 : Enregistrer le candidat avec son CV physique et ses données
                        # Repositionner le fichier pour le ré-envoyer
                        uploaded_file.seek(0)
                        form_data = {
                            "name": name,
                            "mail": email,
                            "phone": phone,
                            "profil": pred_profile,
                            "department": pred_department,
                            "cv_text": anonymized_text
                        }
                        files_payload = {"file": (uploaded_file.name, uploaded_file.read(), "application/pdf")}
                        
                        save_response = requests.post(
                            f"{API_URL}/api/candidates", 
                            data=form_data, 
                            files=files_payload
                        )
                        
                        if save_response.status_code == 200:
                            st.success("Candidature soumise avec succès !")
                            
                            # Dictionnaire de description des départements
                            DEPARTMENTS_DESC = {
                                "IT": "IT (Informatique / Technologies de l'Information)",
                                "PDR": "PDR (Production / Recherche & Développement)",
                                "LT": "LT (Logistique & Transport)",
                                "CM": "CM (Commerce & Marketing)",
                                "FC": "FC (Finance & Comptabilité)",
                                "HR": "HR (Ressources Humaines)",
                                "Other": "Other (Autre)"
                            }
                            dept_desc = DEPARTMENTS_DESC.get(pred_department.upper(), pred_department.upper())

                            # Affichage de la carte de prédiction
                            st.markdown(f"""
                                <div class="prediction-card">
                                    <h4 style="margin-top:0; color:#1d1d1f;">Résultats de la Classification Automatique</h4>
                                    <p><b>Département affecté :</b> <span style="color:#0071e3; font-weight:600;">{dept_desc}</span></p>
                                    <p><b>Profil détecté :</b> <span style="color:#34c759; font-weight:600;">{pred_profile.title()}</span></p>
                                </div>
                            """, unsafe_allow_html=True)
                            
                            # Démo de l'anonymisation RGPD (argument fort pour le CV !)
                            with st.expander("Voir l'aperçu de votre CV anonymisé en base de données (Conformité RGPD)"):
                                st.write("Le système a automatiquement masqué vos identifiants personnels (emails et téléphones) dans le texte extrait :")
                                st.text_area("Texte extrait et sécurisé :", value=anonymized_text, height=180, disabled=True)
                        else:
                            st.error(f"Erreur d'enregistrement : {save_response.json().get('detail')}")
                    else:
                        st.error(f"Erreur de prédiction : {predict_response.json().get('detail')}")
                except Exception as e:
                    st.error(f"Impossible de se connecter au backend API : {e}")
    else:
        st.warning("Veuillez remplir tous les champs obligatoires (*) et uploader votre CV pour pouvoir soumettre.")

st.sidebar.markdown("### Guide")
st.sidebar.write("Cette interface interagit directement avec le service FastAPI backend. Vos informations et votre CV sont anonymisés en direct avant d'être sauvegardés.")
