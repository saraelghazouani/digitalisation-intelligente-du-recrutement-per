# Digitalisation Intelligente du Recrutement

## Contenu du projet

### 1. `interface_utilisateur/`
**Objectif principal :**  
Permettre aux recruteurs de sélectionner automatiquement les candidats correspondant à des profils et compétences spécifiques en un seul clic, éliminant ainsi la recherche manuelle et le gaspillage de temps.

**Fonctionnalités clés :**
- Dashboard pour recruteurs
- Filtrage intelligent par compétences, expérience, département
- Export des résultats

---

### 2. `site_web/`
**Objectif principal :**  
Permettre aux candidats de déposer leurs CV en ligne sans se déplacer. Une fois le CV validé, le programme analyse le document pour définir le département et le profil du candidat.

**Contenu :**
- Pages d'information sur l'entreprise
- Interface de candidature en ligne
- Système de téléchargement et validation de CV
- Système de matching IA
- Attribution automatique de département/profil

---

### 3. `NLP & ML/`
**Contenu :**
- Notebooks de traitement NLP des données
- Modèles de machine learning (Notebooks)
- Modèles pré-entraînés téléchargés
- Vectoriseurs et embeddings

**Technologies :**
- Natural Language Processing (NLP)
- Machine Learning (classification automatique)

---

### 4. `data/`
**Contenu :**
- Jeu de données utilisé pour l'entraînement
- - Jeux de données bruts
- Format `.csv`

---

### 5. `CV_de_Projet/`
**Contenu :**
- CV utilisés dans le projet Format PDF
- Fichiers `.py` pour :
  - Extraire le contenu des CV
  - Affecter les "targets" (Profil,Department) pour chaque CV
