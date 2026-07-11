import os
import pickle as pk
from typing import List, Optional
from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from collections import Counter

# Imports locaux
from database import init_db, get_db_connection, release_db_connection
import nlp_utils

app = FastAPI(
    title="API de Digitalisation et Matching de CV",
    description="API FastAPI pour extraire, anonymiser, classer et rechercher des candidats à l'aide du Machine Learning et du NLP.",
    version="1.0.0"
)

# Configuration CORS pour autoriser l'accès depuis le frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Répertoires de stockage
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploaded_resumes")
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# Charger les modèles et vectoriseurs au démarrage de l'application
MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")
try:
    model_profile = pk.load(open(os.path.join(MODELS_DIR, "model_profile.pkl"), "rb"))
    model_department = pk.load(open(os.path.join(MODELS_DIR, "model_department.pkl"), "rb"))
    vectorizer_profile = pk.load(open(os.path.join(MODELS_DIR, "vectorizer_profile.pkl"), "rb"))
    vectorizer_department = pk.load(open(os.path.join(MODELS_DIR, "vectorizer_department.pkl"), "rb"))
    print("Modèles et vectoriseurs chargés avec succès.")
except Exception as e:
    print(f"Erreur lors du chargement des modèles ML : {e}")

@app.on_event("startup")
def startup_event():
    """Événement lancé au démarrage de l'API."""
    init_db()

class CandidateCreate(BaseModel):
    name: str
    mail: Optional[str] = None
    phone: Optional[str] = None
    profil: str
    department: str
    cv_text: str
    cv_path: str

@app.post("/api/predict")
async def predict_cv(file: UploadFile = File(...)):
    """
    Reçoit un fichier PDF de CV, extrait le texte, l'anonymise pour la RGPD,
    le nettoie et prédit le Profil et le Département associés.
    """
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Seuls les fichiers PDF sont acceptés.")
        
    try:
        # Lire le fichier en mémoire
        file_bytes = await file.read()
        
        # Nous devons écrire le fichier temporairement en mémoire pour pdfplumber
        # ou utiliser un wrapper. pdfplumber accepte les objets de type fichier.
        import io
        pdf_file = io.BytesIO(file_bytes)
        
        raw_text = nlp_utils.extract_text_from_pdf(pdf_file)
        if not raw_text.strip():
            raise HTTPException(status_code=400, detail="Impossible d'extraire du texte de ce fichier PDF.")
            
        # 1. Anonymisation RGPD (Emails & Téléphones)
        anonymized_text = nlp_utils.anonymize_text(raw_text)
        
        # 2. Prétraitement NLP pour les modèles
        cleaned_text = nlp_utils.preprocess_text(anonymized_text)
        
        if not cleaned_text.strip():
            raise HTTPException(status_code=400, detail="Le texte nettoyé est vide après suppression des stopwords.")
            
        # 3. Vectorisation et Prédiction
        vec_profile = vectorizer_profile.transform([cleaned_text])
        vec_department = vectorizer_department.transform([cleaned_text])
        
        pred_profile = model_profile.predict(vec_profile)[0]
        pred_department = model_department.predict(vec_department)[0]
        
        return {
            "filename": file.filename,
            "raw_text_sample": raw_text[:300] + "...",
            "anonymized_text": anonymized_text,
            "cleaned_text": cleaned_text,
            "predicted_profile": pred_profile,
            "predicted_department": pred_department
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur de traitement du CV : {str(e)}")

@app.post("/api/candidates")
async def save_candidate(
    name: str = Form(...),
    mail: Optional[str] = Form(None),
    phone: Optional[str] = Form(None),
    profil: str = Form(...),
    department: str = Form(...),
    cv_text: str = Form(...),
    file: UploadFile = File(...)
):
    """
    Enregistre un candidat en base de données PostgreSQL et sauvegarde son CV PDF physiquement.
    """
    try:
        # Sauvegarde physique du fichier
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        # S'assurer d'avoir un nom unique si collision
        base, extension = os.path.splitext(file.filename)
        counter = 1
        while os.path.exists(file_path):
            file_path = os.path.join(UPLOAD_DIR, f"{base}_{counter}{extension}")
            counter += 1
            
        # Enregistrer sur le disque
        file_bytes = await file.read()
        with open(file_path, "wb") as f:
            f.write(file_bytes)
            
        # Insertion SQL
        conn = get_db_connection()
        cur = conn.cursor()
        query = """
            INSERT INTO condidat (name, mail, phone, profil, department, cv_text, cv_path)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            RETURNING id
        """
        cur.execute(query, (name, mail, phone, profil, department, cv_text, file_path))
        conn.commit()
        candidate_id = cur.fetchone()[0]
        cur.close()
        release_db_connection(conn)
        
        return {
            "status": "success",
            "message": "Candidat enregistré avec succès",
            "candidate_id": candidate_id,
            "cv_path": file_path
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur d'insertion en base de données : {str(e)}")

@app.get("/api/candidates")
def search_candidates(
    department: Optional[str] = Query(None),
    profil: Optional[str] = Query(None),
    skills: Optional[str] = Query(None) # Liste de compétences séparées par des virgules
):
    """
    Recherche et filtre les candidats dans la base PostgreSQL.
    Si des compétences sont fournies, trie les candidats par pertinence.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    
    query = "SELECT name, mail, phone, cv_path, cv_text, profil, department, created_at FROM condidat WHERE 1=1"
    params = []
    
    if department:
        query += " AND department = %s"
        params.append(department)
    if profil:
        # Gérer la normalisation du profil (comme dans l'interface Tkinter)
        profile_map = {
            "Intern Observation": "intern observation",
            "Intern PFA": "intern PFA",
            "Intern PFE": "intern PFE",
            "Employee": "employee"
        }
        normalized_profile = profile_map.get(profil, profil.lower())
        query += " AND profil = %s"
        params.append(normalized_profile)
        
    try:
        cur.execute(query, tuple(params))
        rows = cur.fetchall()
        cur.close()
        release_db_connection(conn)
        
        candidates = [
            {
                "name": row[0],
                "mail": row[1],
                "phone": row[2],
                "cv_path": row[3],
                "cv_text": row[4],
                "profil": row[5],
                "department": row[6],
                "created_at": row[7]
            }
            for row in rows
        ]
        
        # Si le recruteur a spécifié des compétences, on applique le score et on trie
        if skills:
            skill_list = [s.strip().lower() for s in skills.split(",") if s.strip()]
            for cand in candidates:
                total_occurrences = 0
                cv_words = cand["cv_text"].lower().split()
                for skill in skill_list:
                    skill_words = skill.split()
                    for word in skill_words:
                        total_occurrences += cv_words.count(word)
                cand["match_score"] = total_occurrences
            
            # Trier par match_score décroissant
            candidates = sorted(candidates, key=lambda x: x["match_score"], reverse=True)
            
        return candidates
        
    except Exception as e:
        if cur:
            cur.close()
        release_db_connection(conn)
        raise HTTPException(status_code=500, detail=f"Erreur de requête SQL : {str(e)}")

@app.get("/api/analytics")
def get_analytics():
    """
    Génère des agrégats statistiques sur la base de données de recrutement
    pour alimenter des graphiques Plotly côté frontend.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    
    analytics_data = {}
    
    try:
        # 1. Distribution par Département
        cur.execute("SELECT department, COUNT(*) FROM condidat GROUP BY department")
        dept_dist = {row[0]: row[1] for row in cur.fetchall()}
        analytics_data["department_distribution"] = dept_dist
        
        # 2. Distribution par Profil
        cur.execute("SELECT profil, COUNT(*) FROM condidat GROUP BY profil")
        profil_dist = {row[0]: row[1] for row in cur.fetchall()}
        analytics_data["profile_distribution"] = profil_dist
        
        # 3. Évolution des soumissions (temporel)
        cur.execute("SELECT DATE(created_at) as date, COUNT(*) FROM condidat GROUP BY DATE(created_at) ORDER BY date")
        timeline = [{"date": str(row[0]), "count": row[1]} for row in cur.fetchall()]
        analytics_data["submission_timeline"] = timeline
        
        # 4. Compétences les plus communes (Analyse de texte)
        cur.execute("SELECT cv_text FROM condidat")
        all_cvs = cur.fetchall()
        
        # On va compter la fréquence de mots clés techniques prédéfinis pertinents
        technical_keywords = [
            "python", "java", "sql", "oracle", "javascript", "html", "css", "machine", "learning",
            "marketing", "sales", "finance", "accounting", "logistics", "supply", "chain", "transport",
            "communication", "management", "docker", "git", "aws", "excel", "budget", "react", "php"
        ]
        
        word_counts = Counter()
        for row in all_cvs:
            cv_text = row[0] or ""
            words = cv_text.lower().split()
            # Compter uniquement les mots qui correspondent à des technologies/compétences clés
            matched_keywords = [w for w in words if w in technical_keywords]
            word_counts.update(matched_keywords)
            
        analytics_data["top_skills"] = dict(word_counts.most_common(10))
        
        cur.close()
        release_db_connection(conn)
        return analytics_data
        
    except Exception as e:
        if cur:
            cur.close()
        release_db_connection(conn)
        raise HTTPException(status_code=500, detail=f"Erreur d'analyse statistique : {str(e)}")

from fastapi.responses import FileResponse

@app.get("/api/cv")
def get_cv_file(path: str):
    """
    Sert un fichier CV PDF à partir de son chemin de fichier stocké.
    """
    if os.path.exists(path):
        return FileResponse(path, media_type="application/pdf")
    else:
        raise HTTPException(status_code=404, detail="Fichier CV non trouvé.")

# Pour exécuter le serveur en local en lançant python main.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
