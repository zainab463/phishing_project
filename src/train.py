# Charger les données emails
import pandas as pd
data = pd.read_csv('data/emails.csv', encoding='utf-8')

# Nettoyer le texte
import re
def clean_text(text):
    text = text.lower()                          # tout en minuscules
    text = re.sub(r'http\S+', ' ', text)         # enlever les liens
    text = re.sub(r'[^a-z0-9\s]', ' ', text)    # enlever caractères spéciaux
    text = re.sub(r'\s+', ' ', text).strip()    # enlever espaces multiples
    return text

data['text'] = (data['subject'] + ' ' + data['body']).apply(clean_text)

# Transformer le texte en vecteurs (TF-IDF)
from sklearn.feature_extraction.text import TfidfVectorizer
vectorizer = TfidfVectorizer(max_features=10000)
X = vectorizer.fit_transform(data['text'])
y = data['label']

# Diviser le dataset (train/test)
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.5, random_state=42, stratify=y
)



#  Entraîner le modèle  
from sklearn.linear_model import LogisticRegression
model = LogisticRegression(max_iter=1000, class_weight='balanced')
model.fit(X_train, y_train)

# Évaluer la performance
from sklearn.metrics import classification_report
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

# Sauvegarder le modèle et le vectorizer
import joblib, os
os.makedirs('models', exist_ok=True)
joblib.dump(model, 'models/model.joblib')
joblib.dump(vectorizer, 'models/vectorizer.joblib')

