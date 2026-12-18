# Détection automatique de phishing

Application de Machine Learning qui analyse le **sujet** et le **contenu** d'un email et indique s'il s'agit d'une tentative de **phishing** ou d'un email **légitime**, avec une probabilité.

## Fonctionnement

1. **Nettoyage du texte** : minuscules, suppression des liens et des caractères spéciaux.
2. **Vectorisation TF-IDF** : transformation du texte en vecteurs numériques.
3. **Classification** : régression logistique (scikit-learn) avec équilibrage des classes.
4. **Interface web** : application Streamlit pour tester un email en direct.

## Structure du projet

```
phishing_project/
├── app.py               # Interface web (Streamlit)
├── data/
│   └── emails.csv       # Jeu de données d'exemple (subject, body, label)
├── models/
│   ├── model.joblib     # Modèle entraîné
│   └── vectorizer.joblib# Vectoriseur TF-IDF
├── src/
│   ├── train.py         # Entraînement et évaluation du modèle
│   ├── predict.py       # Fonction de prédiction
│   └── test_report.py   # Rapport de classification sur tout le dataset
└── requirements.txt
```

## Installation

```bash
git clone https://github.com/zainab463/phishing_project.git
cd phishing_project
python -m venv venv
# Windows : venv\Scripts\activate   |   Linux/macOS : source venv/bin/activate
pip install -r requirements.txt
```

## Utilisation

Toutes les commandes se lancent depuis la racine du projet.

```bash
# Entraîner le modèle
python src/train.py

# Tester quelques emails d'exemple
python src/predict.py

# Lancer l'interface web
streamlit run app.py
```

## Données

`data/emails.csv` contient des emails d'exemple en français, étiquetés `1` (phishing) ou `0` (légitime). Ce jeu de données est petit et sert à la démonstration ; les résultats s'amélioreront avec un dataset plus large.

## Technologies

Python · pandas · scikit-learn · joblib · Streamlit

## Auteure

**Zainab Miladi** — Ingénierie des systèmes informatiques, réseaux et cybersécurité
GitHub : [@zainab463](https://github.com/zainab463)
