# Automatic Phishing Detection

A Machine Learning application that analyzes the **subject** and **body** of an email and predicts whether it is a **phishing** attempt or a **legitimate** email, with a probability score.

## How it works

1. **Text cleaning**: lowercasing, removal of links and special characters.
2. **TF-IDF vectorization**: the text is turned into numerical vectors.
3. **Classification**: logistic regression (scikit-learn) with class balancing.
4. **Web interface**: a Streamlit app to test any email live.

## Project structure

```
phishing_project/
├── app.py                # Web interface (Streamlit)
├── data/
│   └── emails.csv        # Sample dataset (subject, body, label)
├── models/
│   ├── model.joblib      # Trained model
│   └── vectorizer.joblib # TF-IDF vectorizer
├── src/
│   ├── train.py          # Model training and evaluation
│   ├── predict.py        # Prediction function
│   └── test_report.py    # Classification report on the whole dataset
└── requirements.txt
```

## Installation

```bash
git clone https://github.com/zainab463/phishing_project.git
cd phishing_project
python -m venv venv
# Windows: venv\Scripts\activate   |   Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
```

## Usage

Run all commands from the project root.

```bash
# Train the model
python src/train.py

# Test a few sample emails
python src/predict.py

# Launch the web interface
streamlit run app.py
```

## Data

`data/emails.csv` contains sample emails in French, labeled `1` (phishing) or `0` (legitimate). This dataset is small and meant for demonstration; results will improve with a larger dataset.

## Tech stack

Python · pandas · scikit-learn · joblib · Streamlit

## Author

**Zainab Miladi** — [@zainab463](https://github.com/zainab463)
