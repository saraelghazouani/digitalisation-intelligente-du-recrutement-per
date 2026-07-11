import os
import numpy as np
import pandas as pd
import pickle as pk
import pdfplumber
import streamlit as st
import re
import string
import psycopg2
from psycopg2 import sql
import nltk 
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('stopwords')
nltk.download('wordnet')

st.markdown("""
    <style>
        .css-1d391kg {
            background-color: #f0f0f0;
        }
        body {
            background-color: pink;
        }
        h1 {
            color: #B0E0E6;
        }
        p {
            color: #BBFFFF;
        }
    </style>
""", unsafe_allow_html=True)


# Load models and vectorizers
model1 = pk.load(open('model.pkl', 'rb'))
model2 = pk.load(open('model2.pkl', 'rb'))
vectoriser = pk.load(open('CountVectorize.pkl', 'rb'))
vectoriser2 = pk.load(open('CountVectorize2.pkl', 'rb'))


# Preprocess text cv function
def preprocess_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    lemmatizer = WordNetLemmatizer()
    text = ' '.join([lemmatizer.lemmatize(word) for word in text.split()])

    stop_words_normal = set(stopwords.words('english'))
    personal_stop_words = set([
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

    stop_words = stop_words_normal.union(personal_stop_words)
    text = ' '.join([word for word in text.split() if word not in stop_words])

    text = text.translate(str.maketrans('', '', string.punctuation)).lower()
    text = ' '.join([mot for mot in text.split() if not re.search(r'\d', mot)])
    text = ' '.join([mot for mot in text.split() if len(mot) < 12])

    return text


# -----------------------------------
#  🔌 Connexion PostgreSQL
# -----------------------------------
def connect_postgre():
    try:
        #nb: change the connection parameters as per your local machine
        conn = psycopg2.connect(
            host="localhost",
            database="cv_db",
            user="postgres",
            password="haniabou"
        )
        return conn
    except Exception as e:
        st.error(f"Erreur connexion PostgreSQL : {e}")
        return None


#check upload cv
#candidat informations
#nb: change the save_dir path as per your local machine
def main():
    st.title('UPLOAD CV')

    uploaded_file = st.file_uploader("Upload your resume here", type=["pdf"])

    full_name = st.text_input("Full Name", value="")
    email_input = st.text_input("Email", value="")
    phone_number = st.text_input("Phone Number", value="")

    text = ""
    if uploaded_file is not None:
        with pdfplumber.open(uploaded_file) as pdf:
            text += pdf.pages[0].extract_text()

    if st.button('Send'):
        if not text:
            st.error("The PDF has no extractable text.")
            return

        preprocessed_text = preprocess_text(text)

        text_vector = vectoriser.transform([preprocessed_text])
        text_vector2 = vectoriser2.transform([preprocessed_text])

        predicted_profil = model1.predict(text_vector)[0]
        predicted_department = model2.predict(text_vector2)[0]

        st.success("Successfully processed CV ")

        if predicted_department != "other":

            # Save file locally
            save_dir = 'C:\\Documents\\Projet ML\\cv telecharge'
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)

            file_path = os.path.join(save_dir, uploaded_file.name)
            with open(file_path, 'wb') as f:
                f.write(uploaded_file.getbuffer())

            # -----------------------------------
            #  INSERT INTO PostgreSQL
            # -----------------------------------
            conn = connect_postgre()
            if conn:
                try:
                    cur = conn.cursor()

                    query = """
                        INSERT INTO condidat (name, mail, phone, profil, department, cv_text, cv_path)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """

                    cur.execute(query, (
                        full_name,
                        email_input,
                        phone_number,
                        predicted_profil,
                        predicted_department,
                        preprocessed_text,
                        file_path
                    ))

                    conn.commit()
                    cur.close()
                    conn.close()

                    st.success("CV saved successfully")

                except Exception as e:
                    st.error(f"Erreur : {e}")


if __name__ == "__main__":
    main()