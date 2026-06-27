# AI Social Media Scam Detector 🕵️‍♂️🤖

An AI-powered system designed to detect and flag fraudulent activities, scams, phishing attempts, and malicious bots across various social media platforms using Machine Learning and Natural Language Processing (NLP).

---

## 🚀 Features

*   **Real-time Post Analysis:** Scans social media posts, comments, and direct messages for suspicious patterns.
*   **Phishing Link Detection:** Extracts and verifies URLs against blacklists and uses heuristic analysis to spot fake websites.
*   **User Profile Verification:** Analyzes account creation date, follower-to-following ratio, and posting behavior to detect bots/scammers.
*   **Sentiment & Intent Analysis:** Uses NLP to identify high-pressure tactics (e.g., "Urgent investment opportunity!", "You won a lottery!").
*   **Multi-Platform Support:** Structured to integrate with Twitter/X, Instagram, Facebook, and LinkedIn APIs.
*   **Interactive Dashboard:** A clean UI to visualize threat levels, scam categories, and historical data.

---

## 🛠️ Tech Stack

*   **Backend:** Python, FastAPI / Flask
*   **Machine Learning/NLP:** Scikit-learn, TensorFlow / PyTorch, Hugging Face (Transformers)
*   **Frontend (Optional):** React.js / Streamlit
*   **Database:** PostgreSQL / MongoDB (for storing flagged patterns and logs)
*   **APIs:** Official Social Media APIs (Tweepy, etc.)

---

## 📂 Project Structure

```text
ai-social-media-scam-detector/
│
├── data/                  # Datasets for training and testing
├── models/                # Trained ML models and tokenizers
├── src/
│   ├── __init__.py
│   ├── preprocessing.py   # Text cleaning and URL extraction
│   ├── detector.py        # Core AI inference logic
│   └── app.py             # API / Web server entry point
│
├── notebooks/             # Jupyter notebooks for EDA and model training
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # Project documentation
