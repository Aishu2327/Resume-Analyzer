import joblib

model = joblib.load("ml_models/domain_model.pkl")
vectorizer = joblib.load("ml_models/tfidf_vectorizer.pkl")


def predict_domain(resume_text):

    resume_vector = vectorizer.transform([resume_text])

    prediction = model.predict(resume_vector)[0]

    probs = model.predict_proba(resume_vector)[0]

    print("All Probabilities:")
    for domain, prob in zip(model.classes_, probs):
        print(domain, round(prob * 100, 2))

    confidence = max(probs) * 100

    return prediction, round(confidence, 2)

# ---------------- TEST CODE ----------------

sample_resume = """
Python Developer

Skills:
Python, Machine Learning, Deep Learning,
TensorFlow, PyTorch, Pandas, NumPy,
Scikit-learn, SQL, Data Analysis,
Natural Language Processing

Projects:
Built machine learning models for classification.
Developed NLP applications using TensorFlow.
Created data visualization dashboards.
Worked with large datasets using Python and SQL.

Education:
Bachelor of Technology in Computer Science.
"""