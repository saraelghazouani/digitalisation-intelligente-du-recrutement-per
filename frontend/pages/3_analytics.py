import streamlit as st
import requests
import os
import pandas as pd
import plotly.express as px

# Configuration de la page
st.set_page_config(page_title="Analytique RH", layout="wide")

# CSS Personnalisé
st.markdown("""
    <style>
        .title-analytics {
            color: #ff9500;
            font-weight: 700;
        }
    </style>
""", unsafe_allow_html=True)

# URL de l'API Backend
API_URL = os.getenv("API_URL", "http://localhost:8000")

st.markdown('<h1 class="title-analytics">HR Analytics & KPIs</h1>', unsafe_allow_html=True)
st.write("Visualisez les indicateurs clés (KPIs) du vivier de candidats et analysez les tendances de compétences.")

st.write("---")

# Essayer de récupérer les données du backend
real_data_loaded = False
analytics_data = {}

try:
    response = requests.get(f"{API_URL}/api/analytics")
    if response.status_code == 200:
        analytics_data = response.json()
        # Vérifier si la base de données contient au moins quelques données
        if analytics_data.get("department_distribution"):
            real_data_loaded = True
except Exception as e:
    # Le backend n'est pas joignable ou vide
    pass

# Option d'affichage de données de démo s'il n'y a pas encore de vrais candidats
if not real_data_loaded:
    st.info("La base de données est actuellement vide. Nous affichons des données de démonstration interactives pour illustrer le fonctionnement du dashboard.")
    
    # Données fictives pour la démo
    analytics_data = {
        "department_distribution": {
            "IT": 45,
            "HR": 12,
            "FC": 8,
            "CM": 18,
            "LT": 15,
            "PDR": 7
        },
        "profile_distribution": {
            "intern observation": 15,
            "intern PFA": 25,
            "intern PFE": 35,
            "employee": 30
        },
        "submission_timeline": [
            {"date": "2026-07-05", "count": 2},
            {"date": "2026-07-06", "count": 5},
            {"date": "2026-07-07", "count": 4},
            {"date": "2026-07-08", "count": 8},
            {"date": "2026-07-09", "count": 12},
            {"date": "2026-07-10", "count": 15},
            {"date": "2026-07-11", "count": 20}
        ],
        "top_skills": {
            "python": 38,
            "sql": 30,
            "machine learning": 25,
            "marketing": 18,
            "excel": 15,
            "management": 14,
            "docker": 12,
            "git": 20,
            "communication": 22,
            "finance": 10
        }
    }

# ----------------------------------------------------
#  Rendu des Graphiques Plotly
# ----------------------------------------------------

# Ligne 1 : Répartition par Département & Distribution des Profils
col1, col2 = st.columns(2)

with col1:
    st.subheader("Répartition des Candidats par Département")
    dept_df = pd.DataFrame(list(analytics_data["department_distribution"].items()), columns=["Département", "Nombre"])
    # Traduction des abréviations de département
    DEPARTMENTS_DESC = {
        "IT": "IT (Informatique)",
        "PDR": "PDR (Production & R&D)",
        "LT": "LT (Logistique & Transport)",
        "CM": "CM (Commerce & Marketing)",
        "FC": "FC (Finance & Comptabilité)",
        "HR": "HR (Ressources Humaines)",
        "Other": "Other (Autre)"
    }
    dept_df["Département"] = dept_df["Département"].map(lambda x: DEPARTMENTS_DESC.get(x.upper(), x))
    fig_dept = px.pie(
        dept_df, 
        values="Nombre", 
        names="Département", 
        hole=0.4, 
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig_dept.update_layout(margin=dict(t=0, b=0, l=0, r=0))
    st.plotly_chart(fig_dept, use_container_width=True)

with col2:
    st.subheader("Distribution par Type de Profil (Niveaux)")
    profile_df = pd.DataFrame(list(analytics_data["profile_distribution"].items()), columns=["Profil", "Candidats"])
    profile_df["Profil"] = profile_df["Profil"].str.title()
    fig_profile = px.bar(
        profile_df, 
        x="Profil", 
        y="Candidats", 
        color="Profil",
        color_discrete_sequence=px.colors.qualitative.Safe
    )
    fig_profile.update_layout(showlegend=False, margin=dict(t=10, b=10, l=10, r=10))
    st.plotly_chart(fig_profile, use_container_width=True)

st.write("---")

# Ligne 2 : Chronologie des candidatures & Compétences les plus populaires
col3, col4 = st.columns(2)

with col3:
    st.subheader("Chronologie des Candidatures Soumises")
    timeline_df = pd.DataFrame(analytics_data["submission_timeline"])
    # Convertir en type date
    timeline_df["date"] = pd.to_datetime(timeline_df["date"])
    fig_time = px.area(
        timeline_df, 
        x="date", 
        y="count",
        labels={"date": "Date de soumission", "count": "Nombre de candidatures"},
        color_discrete_sequence=["#ff9500"]
    )
    fig_time.update_layout(margin=dict(t=10, b=10, l=10, r=10))
    st.plotly_chart(fig_time, use_container_width=True)

with col4:
    st.subheader("Top des Mots-Clés / Compétences les plus Fréquents")
    skills_df = pd.DataFrame(list(analytics_data["top_skills"].items()), columns=["Compétence", "Occurrences"])
    skills_df = skills_df.sort_values(by="Occurrences", ascending=True)
    fig_skills = px.bar(
        skills_df, 
        x="Occurrences", 
        y="Compétence", 
        orientation="h",
        color="Occurrences",
        color_continuous_scale="Oranges"
    )
    fig_skills.update_layout(coloraxis_showscale=False, margin=dict(t=10, b=10, l=10, r=10))
    st.plotly_chart(fig_skills, use_container_width=True)

st.sidebar.markdown("### Statistiques Globales")
total_candidates = sum(analytics_data["department_distribution"].values())
st.sidebar.metric("Total Candidats", total_candidates)
st.sidebar.metric("Top Département", max(analytics_data["department_distribution"], key=analytics_data["department_distribution"].get).upper())
