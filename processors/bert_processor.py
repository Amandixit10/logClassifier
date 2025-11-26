from sentence_transformers import SentenceTransformer
import joblib

model = SentenceTransformer('all-MiniLM-L6-v2')
clf = joblib.load("models/log_classifier.joblib")

def classify_with_bert(message: str) -> str:
    embedding = model.encode([message])
    pred = clf.predict(embedding)[0]
    return pred
