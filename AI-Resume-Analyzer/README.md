# 🚀 Resume Genius

### AI-Powered Resume Analysis, ATS Scoring & Career Recommendations

Resume Genius is an intelligent resume analysis platform built using Python 3.12, Streamlit, NLP, and Machine Learning. It helps candidates analyze their resumes, identify missing skills, calculate ATS scores, receive career recommendations, and improve their chances of getting shortlisted.

---

## 👩‍💻 Developed By

**Aishwarya Rustagi**

---

## 📌 About The Project

Resume Genius extracts information from resumes using Natural Language Processing (NLP) and analyzes candidate profiles based on skills, education, experience, and resume structure.

The platform provides:

* Resume Parsing
* ATS Score Calculation
* Skill Extraction
* Resume Classification
* Job Role Prediction
* Course Recommendations
* Resume Improvement Suggestions
* Experience Level Detection

---

## ✨ Features

### 📄 Resume Analysis

* Personal Information Extraction
* Skills Extraction
* Degree Extraction
* Contact Information Detection
* Resume Content Parsing

### 🎯 ATS Optimization

* ATS Compatibility Score
* Resume Quality Assessment
* Resume Improvement Suggestions
* Missing Section Detection

### 🤖 AI & Machine Learning

* Resume Domain Classification
* Job Role Prediction
* NLP-Based Resume Analysis
* Skill-Based Recommendation Engine

### 📚 Recommendations

* Skill Recommendations
* Course Recommendations
* Career Guidance
* Resume Enhancement Tips

### 📊 Analytics

* ATS Score Visualization
* Experience Level Detection
* Resume Strength Analysis

---

## 🧠 Technologies Used

### Frontend

* Streamlit
* HTML
* CSS

### Backend

* Python 3.12

### Database

* MySQL

### AI / ML

* Scikit-Learn
* Natural Language Processing (NLP)

### Libraries

* pandas
* numpy
* nltk
* spaCy
* pdfminer.six
* plotly
* streamlit-tags
* pymysql

---

## 🏗️ Project Structure

```text
Resume_Genius/
│
├── App/
│   ├── App.py
│   ├── Courses.py
│   ├── requirements.txt
│   │
│   ├── Logo/
│   │   ├── logo.png
│   │   └── resume.png
│   │
│   ├── Uploaded_Resumes/
│   │
│   ├── resume_engine/
│   │   ├── __init__.py
│   │   ├── parser.py
│   │   ├── extractor.py
│   │   ├── skills.py
│   │   ├── ats.py
│   │   └── constants.py
│
├── README.md
└── LICENSE
```

---

## ⚙️ Requirements

* Python 3.12
* MySQL Server 8+
* Visual Studio Code

---

## 🚀 Installation

### Clone Repository

```bash
git clone <your-repository-url>

cd Resume_Genius
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Download SpaCy Model

```bash
python -m spacy download en_core_web_sm
```

### Configure Database

Create MySQL database:

```sql
CREATE DATABASE resume_genius;
```

Update database credentials inside:

```text
App.py
```

---

## ▶️ Run Application

```bash
streamlit run App.py
```

Open browser:

```text
http://localhost:8501
```

---

## 🎯 Future Enhancements

* Resume Classification using Scikit-Learn
* Job Role Prediction Model
* Resume Similarity Matching
* Recruiter Dashboard
* Resume Ranking System
* AI Interview Preparation
* Resume Chat Assistant

---

## 📸 Application Preview

### Resume Upload

* Upload PDF Resume
* Extract Resume Information
* Analyze Candidate Profile

### ATS Analysis

* ATS Compatibility Score
* Resume Strength Report
* Missing Section Detection

### Skill Recommendation

* Recommended Skills
* Domain Identification
* Career Suggestions

### Course Recommendation

* Personalized Learning Recommendations
* Career Growth Suggestions

---

## 📄 License

MIT License

Copyright (c) 2026 Aishwarya Rustagi

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

---

## 🙏 Acknowledgements

* spaCy
* NLTK
* Streamlit
* Scikit-Learn
* Pandas
* Open Source Python Community

---

⭐ If you found this project useful, consider giving it a star on GitHub.
