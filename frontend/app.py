import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="Plateforme Recrutement IA",
    page_icon="💼",
    layout="wide",
)

# Style CSS personnalisé Premium pour épater les recruteurs (Wow effect)
st.markdown("""
    <style>
        /* Import d'une police moderne */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');
        
        /* Appliquer la police globale */
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }

        /* En-tête avec dégradé moderne */
        .header-container {
            background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
            padding: 2.5rem;
            border-radius: 15px;
            color: white;
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        
        .header-title {
            font-size: 2.8rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            letter-spacing: 0.5px;
        }
        
        .header-subtitle {
            font-size: 1.2rem;
            font-weight: 300;
            opacity: 0.9;
        }

        /* Cartes de présentation */
        .feature-card {
            background-color: #ffffff;
            padding: 1.8rem;
            border-radius: 12px;
            border-left: 5px solid #0071e3;
            box-shadow: 0 4px 12px rgba(0,0,0,0.05);
            margin-bottom: 1.5rem;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        
        .feature-card:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 18px rgba(0,0,0,0.08);
        }
        
        .feature-icon {
            font-size: 2rem;
            margin-bottom: 0.8rem;
        }
        
        .feature-title {
            font-size: 1.3rem;
            font-weight: 600;
            color: #1d1d1f;
            margin-bottom: 0.6rem;
        }
        
        .feature-desc {
            font-size: 0.95rem;
            color: #515154;
            line-height: 1.5;
        }
    </style>
""", unsafe_allow_html=True)

# Bannière En-tête
st.markdown("""
    <div class="header-container">
        <div class="header-title">Digitalisation Intelligente du Recrutement</div>
        <div class="header-subtitle">Plateforme End-to-End optimisant le matching candidat-recruteur par Intelligence Artificielle</div>
    </div>
""", unsafe_allow_html=True)

# Présentation générale
st.write("### Bienvenue sur votre plateforme de recrutement intelligente.")
st.write("""
Cette solution démontre la mise en œuvre d'un pipeline complet d'acquisition, de traitement NLP, de classification automatique et d'analyse de candidatures.
Conçue dans une optique de niveau production, l'architecture découple totalement le **Frontend (Streamlit)** du **Backend (FastAPI)** et s'intègre avec une base de données **PostgreSQL**.
""")

st.write("---")

# Section des modules (Trois colonnes pour faire écho aux rôles visés)
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📤</div>
            <div class="feature-title">Espace Candidat</div>
            <div class="feature-desc">
                Les candidats déposent leur CV (format PDF) et remplissent leurs coordonnées. 
                Le système extrait le texte, procède à une <b>anonymisation stricte RGPD</b> (téléphones, emails masqués) puis catégorise instantanément le profil et le département cible grâce au Machine Learning.
            </div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="feature-card" style="border-left-color: #34c759;">
            <div class="feature-icon">🔍</div>
            <div class="feature-title">Espace Recruteur</div>
            <div class="feature-desc">
                Permet de rechercher des profils spécifiques. Le recruteur saisit une liste de compétences. 
                Un algorithme de matching calcule la pertinence textuelle (fréquence de mots clés) sur les CV anonymisés pour classer les candidats par pertinence.
            </div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="feature-card" style="border-left-color: #ff9500;">
            <div class="feature-icon">📊</div>
            <div class="feature-title">Dashboard RH & Analytics</div>
            <div class="feature-desc">
                Un espace de Business Intelligence offrant des visualisations interactives (Plotly) :
                statistiques de candidatures par département, distribution des profils (junior/senior/stagiaire),
                timeline d'acquisition et nuage de compétences clés.
            </div>
        </div>
    """, unsafe_allow_html=True)

st.write("---")

# Sidebar
st.sidebar.markdown("### Navigation")
st.sidebar.info("Utilisez le menu ci-dessus pour naviguer entre les différents espaces.")
st.sidebar.markdown("---")
st.sidebar.markdown("**Stack Technique :**")
st.sidebar.markdown("- 🚀 **API :** FastAPI & Uvicorn")
st.sidebar.markdown("- 🤖 **ML/NLP :** NLTK, Scikit-Learn")
st.sidebar.markdown("- 📊 **UI & Visualisation :** Streamlit, Plotly")
st.sidebar.markdown("- 💾 **Stockage :** PostgreSQL")
st.sidebar.markdown("- 🐋 **DevOps :** Docker Compose")
