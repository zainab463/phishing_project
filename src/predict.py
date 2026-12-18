# src/predict.py
import os, re, joblib

# Fonction pour nettoyer le texte
def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'http\S+|www\.\S+', ' ', text)  # enlever les URLs
    text = re.sub(r'[^a-z0-9\s]', ' ', text)      # garder lettres/nombres/espaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Charger le modèle et le vectorizer depuis models/
model = joblib.load(os.path.join("models", "model.joblib"))
vectorizer = joblib.load(os.path.join("models", "vectorizer.joblib"))

# Fonction pour prédire un email
def predict_email(subject, body):
    text = clean_text((subject or "") + " " + (body or ""))
    X = vectorizer.transform([text])
    pred = model.predict(X)[0]
    
    prob = None
    if hasattr(model, "predict_proba"):
        prob = model.predict_proba(X)[0][1]  # probabilité classe 1 (phishing)
        prob = round(prob * 100, 2)         # en pourcentage

    return {"prediction": "phishing" if pred == 1 else "legit", "probability": prob}

# Exemple d'utilisation (uniquement si on lance ce fichier directement)
if __name__ == "__main__":
    emails = [
        ("Compte bloqué", "Cliquez ici pour réactiver votre compte : http://exemple-suspect.com"),
        ("Réunion d'équipe", "Bonjour, la réunion de demain est maintenue à 10h en salle B."),
    ]

    for subject, body in emails:
        result = predict_email(subject, body)
        print(f"Subject: {subject}\nPrediction: {result['prediction']}, Probability: {result['probability']}%\n")
