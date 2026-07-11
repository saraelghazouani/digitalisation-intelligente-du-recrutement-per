import pdfplumber
from deep_translator import GoogleTranslator
from langdetect import detect, DetectorFactory
from langdetect.lang_detect_exception import LangDetectException
import pandas as pd
################ 1              2              3                 4        5
classe_profil=["intern PFA","intern PFE","intern observation","junior","senior"]
classe_deprt=["IT","PDR","LT","CM","FC","HR","other"]
##############   1   2     3     4    5    6     7
data=pd.DataFrame(columns=["cv","profil","department"])

for i in range(107,124):
    #l overture de fichier est la lecture de sont contenue
    text=""
    with pdfplumber.open(f"C:\\Users\\BOUCHOUATA HANIA\\Documents\\CV 2\\CV de Projet\\CV-{i}.pdf") as pdf:
        num_pages = len(pdf.pages)
        if num_pages > 0:
            first_page = pdf.pages[0]
            text = first_page.extract_text()
            if not text:
                continue
                
        else:
            continue
    DetectorFactory.seed = 0
    
    def detect_language(text):
        try:
            language = detect(text)
            return language
        except LangDetectException:
            return 'unknown'
    language = detect_language(text)
    if language=="fr":
        text=GoogleTranslator(target="en",source="auto").translate(text)
    elif language=="unknown":
        continue
    print(text)
    profil=int(input("donner le profile:"))
    dep=int(input("donner le departement:"))
    clean_text = text.replace('\n', ' ')
    new_row = pd.DataFrame({"cv": [clean_text], "profil": [classe_profil[profil-1]], "department": [classe_deprt[dep-1]]})
    data = pd.concat([data, new_row], ignore_index=True)
file_csv="CV6.csv"
data.to_csv(file_csv,index=False)

"""import pdfplumber 
classe_profil=["intern PFA","intern PFE","intern observation","junior","senior"]
classe_deprt=["IT","PDR","LT","CM","FC","HR","other"]
##############   1   2     3     4    5    6     7
data=pd.DataFrame(columns=["cv","profil","department"])
text=""
x=32
with pdfplumber.open(f"CV-{x}.pdf") as pdf:
    # Nombre de pages
    num_pages = len(pdf.pages)
    print(f"Nombre de pages: {num_pages}")
    
    # Lire le contenu de la première page
    if num_pages > 0:
        first_page = pdf.pages[1]
        text = first_page.extract_text()
        if text:
            print("Texte extrait :")
        else:
            print("Aucun texte extrait de la première page.")
    else:
        print("Le fichier PDF ne contient aucune page.")
clean_text = text.replace('\n', ' ')
new_row = pd.DataFrame({"cv": [clean_text], "profil": [classe_profil[4]], "department": [classe_deprt[5]]})
data = pd.concat([data, new_row], ignore_index=True)
file_csv="CV2.csv"
df=pd.concat([df, new_row],ignore_index=True)
df.to_csv(file_csv,index=False)"""