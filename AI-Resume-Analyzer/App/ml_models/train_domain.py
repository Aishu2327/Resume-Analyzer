#import pandas as pd

#df = pd.read_csv("datasets/Resume.csv")

#print("Columns:")
#print(df.columns)

#print("\nShape:")
#print(df.shape)

#print("\nFirst 5 Categories:")
#print(df["Category"].value_counts().head())
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

df = pd.read_csv("datasets/Resume.csv")

domain_map = {
    "INFORMATION-TECHNOLOGY": "Software & IT",
    "ENGINEERING": "Software & IT",

    "DESIGNER": "Design & Media",
    "DIGITAL-MEDIA": "Design & Media",
    "ARTS": "Design & Media",

    "BUSINESS-DEVELOPMENT": "Business & Management",
    "SALES": "Business & Management",
    "HR": "Business & Management",
    "PUBLIC-RELATIONS": "Business & Management",
    "CONSULTANT": "Business & Management",
    "BPO": "Business & Management",

    "ACCOUNTANT": "Finance",
    "BANKING": "Finance",
    "FINANCE": "Finance",

    "HEALTHCARE": "Healthcare",
    "FITNESS": "Healthcare",

    "ADVOCATE": "Legal",

    "TEACHER": "Education",

    "AUTOMOBILE": "Engineering & Core",
    "CONSTRUCTION": "Engineering & Core",
    "AVIATION": "Engineering & Core",
    "AGRICULTURE": "Engineering & Core",

    "APPAREL": "Creative Industries",
    "CHEF": "Creative Industries"
}

df["Domain"] = df["Category"].map(domain_map)

X = df["Resume_str"]
y = df["Domain"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

model.fit(X_train_tfidf, y_train)

joblib.dump(model, "ml_models/domain_model.pkl")
joblib.dump(vectorizer, "ml_models/tfidf_vectorizer.pkl")

y_pred = model.predict(X_test_tfidf)

accuracy = accuracy_score(y_test, y_pred)

print(f"Accuracy: {accuracy*100:.2f}%")
print("Model Saved Successfully!")