import pandas as pd
from predict import predict_email  # Utilise la fonction de predict.py

# Charger le dataset complet
data = pd.read_csv("data/emails.csv", encoding='utf-8')

y_true = data['label'].tolist()
y_pred = []

for idx, row in data.iterrows():
    result = predict_email(row['subject'], row['body'])
    y_pred.append(1 if result['prediction'] == 'phishing' else 0)

# Calcul du rapport de classification
from sklearn.metrics import classification_report
print(classification_report(y_true, y_pred))
