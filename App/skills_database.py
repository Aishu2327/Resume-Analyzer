"""Domain -> skill list, used for skill extraction and skill-gap analysis."""

SKILLS_DB = {
    "Software & IT": [
        "Python", "Java", "C++", "JavaScript", "React", "Node.js", "MongoDB",
        "MySQL", "SQL", "TensorFlow", "PyTorch", "Machine Learning",
        "Deep Learning", "Data Science", "NLP", "Git", "GitHub", "Docker",
        "AWS", "Flask", "Django"
    ],
    "Finance": ["Excel", "Financial Modeling", "Accounting", "Taxation", "Auditing", "QuickBooks", "Investment Banking"],
    "Healthcare": ["Patient Care", "Medical Coding", "Clinical Research", "Healthcare Management"],
    "Education": ["Teaching", "Lesson Planning", "Curriculum Development", "Classroom Management"],
    "Business & Management": ["Leadership", "Project Management", "Strategic Planning", "Business Development", "Marketing", "Communication"],
    "Engineering & Core": ["AutoCAD", "SolidWorks", "MATLAB", "PLC", "Embedded Systems", "Circuit Design"],
    "Design & Media": ["Photoshop", "Illustrator", "Figma", "UI/UX", "Canva", "Premiere Pro"],
    "Creative Industries": ["Content Writing", "Copywriting", "Video Editing", "Photography", "Storyboarding", "Brand Strategy", "Social Media Management"],
    "Legal": ["Contract Drafting", "Legal Research", "Litigation", "Compliance", "Intellectual Property", "Regulatory Affairs"],
}
