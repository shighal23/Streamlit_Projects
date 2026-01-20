import streamlit as st
import PyPDF2
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('stopwords')

SKILLS = [
    "python", "java", "c++", "sql", "html", "css", "javascript",
    "machine learning", "data science", "nlp", "excel", "power bi",
]

JOB_ROLES = {
    "Data Scientist": ["python", "machine learning", "data science", "sql"],
    "web Developer": ["html", "css", "javascript", "python"],
    "Software Developer": ["python", "java", "c++", "sql"],
    "Data Analyst": ["excel", "sql", "power bi", "python"],
}

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text.lower()

def extract_skills(text):
    tokens = word_tokenize(text)
    tokens = [word for word in tokens if word.isalpha()]
    tokens = [word for word in tokens if word not in stopwords.words('english')]

    found_skills = []
    for skills in SKILLS:
        if skills in tokens:
            found_skills.append(skills)

    return list(set(found_skills))

def match_job_roles(skills):
    scores = {}
    for role, req_skills in JOB_ROLES.items():
        match_count = len(set(skills) & set(req_skills))
        scores[role] = match_count

    best_role = max(scores, key=scores.get)
    return best_role, scores[best_role]

st.title("Resume Analyzer App")

st.write("Upload your resume in pdf format to analyze your skills and suggest suitable job roles.")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    resume_text = extract_text_from_pdf(uploaded_file)

    st.subheader("Extracted Resume Skils")
    st.text_area("resume text", resume_text, height=200)

    skills = extract_skills(resume_text)

    st.subheader("Extracted Skills")
    if skills:
        for skill in skills:
            st.write(f"- {skill}")
    else:
        st.write("No matching skills found.")

    role, score = match_job_roles(skills)

    st.subheader("Best Job Role Match")
    st.success(f"{role} (Matched Skills: {score})")


