# 💼 Digitalisation Intelligente du Recrutement par l'IA

Bienvenue dans le dépôt de **Digitalisation Intelligente du Recrutement**, une solution logicielle *end-to-end* conçue pour automatiser, anonymiser et fluidifier le processus de recrutement d'une entreprise à l'aide de l'Intelligence Artificielle et du Traitement Automatique du Langage Naturel (NLP).

Ce projet propose une architecture moderne et découplée (Backend FastAPI + Frontend Streamlit + Base de données PostgreSQL) entièrement conteneurisée avec Docker.

---

## 🚀 Architecture de Production (Docker)

L'application principale est structurée sous forme de microservices dans les répertoires suivants :

### 1. 🖥️ [Frontend Streamlit](file:///c:/Bureau/digitalisation-intelligente-du-recrutement/frontend)
Interface utilisateur interactive et esthétique (Wow effect) développée en Streamlit :
- **Espace Candidat** : Formulaire de candidature et upload de CV (PDF). Extraction, classification en temps réel et anonymisation.
- **Espace Recruteur** : Moteur de recherche multicritère par compétences et matching de pertinence textuelle (fréquence de mots-clés) sur les CV.
- **Dashboard RH & Analytics** : Visualisations interactives avec Plotly (distribution des candidatures par département, typologie de profils, nuage de compétences).

### 2. ⚙️ [Backend FastAPI](file:///c:/Bureau/digitalisation-intelligente-du-recrutement/backend)
API REST robuste et rapide :
- **Endpoints** : Upload et traitement des CV, recherche par pertinence, statistiques analytiques.
- **Moteur IA & NLP** : Prétraitement de texte (NLTK), vectorisation et classification automatique via des modèles Scikit-Learn pré-entraînés (Département et Type de profil).
- **Anonymisation RGPD** : Masquage automatique des adresses emails, numéros de téléphone et métadonnées sensibles avant l'analyse et la comparaison.

### 3. 💾 Base de Données PostgreSQL
Base relationnelle stockant les informations des candidats, les textes extraits des CV et les chemins des fichiers PDF originaux.

---

## 📦 Déploiement et Démarrage Rapide (Docker Compose)

Pour exécuter toute l'application (base de données, API backend et interface frontend) en une seule commande, assurez-vous d'avoir installé [Docker](https://www.docker.com/) et lancez :

```bash
docker compose up --build
```

### 🔗 Accès aux services :
- **Interface Utilisateur (Frontend Streamlit)** : [http://localhost:8501](http://localhost:8501)
- **Documentation de l'API (Swagger UI Backend)** : [http://localhost:8000/docs](http://localhost:8000/docs)
- **Base de données PostgreSQL** : Port `5432`

---

## 📁 Structure du Projet

Le dépôt est organisé ainsi :

```text
├── backend/                       # API REST FastAPI et Logique métier IA
├── frontend/                      # Interface Web interactive Streamlit
├── docker-compose.yml             # Orchestration des conteneurs Docker (DB, Backend, Frontend)
├── Dockerfile.backend             # Fichier de build du service Backend
├── Dockerfile.frontend            # Fichier de build du service Frontend
├── requirements.txt               # Dépendances Python globales
├── .gitignore                     # Fichiers exclus du suivi Git (comme __pycache__)
│
└── 📚 Modules Historiques / Recherche :
    ├── 1-CV de Projet/            # PDF de CV de test & scripts d'extraction brute
    ├── 2-data/                    # Données d'entraînement brutes et nettoyées
    ├── 3-NLP & ML/                # Notebooks Jupyter de recherche, preprocessing et modélisation
    ├── 4-Site web/                # Code d'origine de l'interface et du matching
    └── 5-interface utilisateur/   # Ancienne interface bureau en Tkinter pour les recruteurs
```

---

## 🛠️ Stack Technique principale

- **Frameworks API** : FastAPI, Uvicorn
- **Interface & Visualisation** : Streamlit, Plotly
- **NLP & Intelligence Artificielle** : NLTK, Scikit-Learn (CountVectorizer, classification)
- **Base de données** : PostgreSQL (avec psycopg2)
- **DevOps & Infrastructure** : Docker, Docker Compose

