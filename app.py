import streamlit as st
import joblib, re

# Fonction de nettoyage
def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\.\S+', ' ', text)
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    return re.sub(r'\s+', ' ', text).strip()

# Charger modèle et vectorizer
model = joblib.load("models/model.joblib")
vectorizer = joblib.load("models/vectorizer.joblib")

st.title("Détecteur de phishing")

sujet = st.text_input("Sujet de l'email")
corps = st.text_area("Contenu de l'email")

if st.button("Analyser"):
    texte = clean_text(sujet + " " + corps)
    X = vectorizer.transform([texte])
    pred = model.predict(X)[0]
    prob = round(model.predict_proba(X)[0][1] * 100, 2)
    label = "Phishing" if pred == 1 else "Legitime"
    st.write(f"**Résultat :** {label}")
    st.write(f"**Probabilité (phishing) :** {prob} %")
