import re
import string
import pdfplumber
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk import word_tokenize

# S'assurer que les ressources NLTK sont chargées
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

# Liste personnalisée de mots vides (stop words) du projet
PERSONAL_STOP_WORDS = set([
    'skill','email','linkedin','skills','professional','summary','education',
    'experience','language','anglais','espanol','interets','reading','travling',
    'volunteering','casablanca','marakkech','fes','profil','about me','certifications',
    'french','fluent','arabic','native','kenitra','tanger','agadir','portfolio','link',
    'work','relvant','contact','basics','german','strengths','expertise','background',
    'rabat','oujda','meknes','123','456','7890','123-456-7890','+123-456-7890','@',
    '06-37-01-25-95','adress','oulad','·','zidane','berrechid','certificate',
    'reallygreatsite.com','gmail.com','anywhere','st.','any','city','www.reallygreatsite.com',
    'using','12345','|'
])

def extract_text_from_pdf(file_obj) -> str:
    """Extrait le texte de la première page d'un fichier PDF."""
    text = ""
    try:
        with pdfplumber.open(file_obj) as pdf:
            if len(pdf.pages) > 0:
                first_page = pdf.pages[0]
                text = first_page.extract_text() or ""
    except Exception as e:
        print(f"Erreur d'extraction du PDF : {e}")
    return text

def anonymize_text(text: str) -> str:
    """
    Anonymise le texte pour la conformité RGPD.
    Remplace les emails et numéros de téléphone détectés.
    """
    # Masquer les adresses email
    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    anonymized = re.sub(email_pattern, '[EMAIL MASQUÉ]', text)

    # Masquer les numéros de téléphone (divers formats incluant indicatifs internationaux, formats français/marocains)
    phone_pattern = r'(?:\+?\d{1,3}[-.\s]?)?\(?\d{2,4}\)?[-.\s]?\d{2,4}[-.\s]?\d{2,4}[-.\s]?\d{2,4}|\b\d{10}\b'
    anonymized = re.sub(phone_pattern, '[TÉLÉPHONE MASQUÉ]', anonymized)

    return anonymized

def preprocess_text(text: str) -> str:
    """
    Pipeline NLP complet : 
    Minuscules, nettoyage ponctuation, lemmatisation, stop-words,
    exclusion des chiffres et des mots de plus de 11 caractères.
    """
    # Passage en minuscules
    text = text.lower()
    
    # Nettoyage initial de la ponctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Tokenisation & Lemmatisation
    tokens = word_tokenize(text)
    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [lemmatizer.lemmatize(word) for word in tokens]
    
    # Filtrage des stopwords (anglais et français)
    stop_words_normal = set(stopwords.words('english')).union(set(stopwords.words('french')))
    stop_words = stop_words_normal.union(PERSONAL_STOP_WORDS)
    filtered_words = [word for word in lemmatized_words if word not in stop_words]
    
    # Nettoyage final des restes de ponctuation, mots contenant des chiffres, et mots longs (> 11 caractères)
    cleaned_words = []
    for word in filtered_words:
        # Enlever la ponctuation résiduelle
        word_clean = word.translate(str.maketrans('', '', string.punctuation))
        # Ne pas garder les mots vides après ce nettoyage ou contenant des chiffres
        if word_clean and not re.search(r'\d', word_clean) and len(word_clean) < 12:
            cleaned_words.append(word_clean)
            
    return ' '.join(cleaned_words)
