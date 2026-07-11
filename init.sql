-- Création de la table condidat si elle n'existe pas
CREATE TABLE IF NOT EXISTS condidat (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    mail VARCHAR(255),
    phone VARCHAR(50),
    profil VARCHAR(100),
    department VARCHAR(100),
    cv_text TEXT,
    cv_path TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
