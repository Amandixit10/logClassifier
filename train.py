
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sentence_transformers import SentenceTransformer
import joblib
from processors.regex_processor import classify_with_regex

# Load logs safely
with open("data/production.log", "r", encoding="utf-8") as f:
    lines = f.readlines()

df = pd.DataFrame(lines, columns=["log_message"])
df["log_message"] = df["log_message"].str.strip()  # Remove extra spaces/newlines

# Apply regex classification
df["regex_label"] = df["log_message"].apply(classify_with_regex)
classified_df = df[df["regex_label"].notnull()]

# Train BERT + Logistic Regression
model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(classified_df["log_message"].tolist())
X_train, X_test, y_train, y_test = train_test_split(embeddings, classified_df["regex_label"], test_size=0.3, random_state=42)

clf = LogisticRegression(max_iter=1000)
clf.fit(X_train, y_train)

print(classification_report(y_test, clf.predict(X_test)))
joblib.dump(clf, "models/log_classifier.joblib")
