import streamlit as st
import pickle
from preprocess import clean_text

# Load model & vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.title("🚨 Social Media Scam Detector")

text = st.text_area("Enter social media comment/post:")

if st.button("Check"):
    cleaned = clean_text(text)
    vector = vectorizer.transform([cleaned])
    prediction = model.predict(vector)[0]
    probability = model.predict_proba(vector)[0][1]

    if prediction == 1:
        st.error(f"⚠️ Scam Detected (Confidence: {probability:.2f})")
    else:
        st.success(f"✅ Safe Content (Confidence: {1 - probability:.2f})")
