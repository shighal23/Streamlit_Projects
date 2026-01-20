import streamlit as st
import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

data = {
    "text": [
        "Government launches new education policy",
        "scientists discover cure for cancer",
        "Aliens landed in India last night",
        "win 1 crore rupees by clicking this link",
        "Official election results announced",
        "Miracle medicine makes you lose weight in one week",
    ],
    "label": [1, 1, 0, 0, 1, 0]   # 1 = Real, 0 = Fake
}

df = pd.DataFrame(data)

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    return text

df["text"] = df["text"].apply(clean_text)


vectorizer = TfidfVectorizer()
x = vectorizer.fit_transform(df["text"])
y = df["label"]

model = LogisticRegression()
model.fit(x, y)

st.title("Fake News Detection System")

news = st.text_area("Enter News Text:")

if st.button("Check News"):
    if news.strip() == "":
        st.warning("Please enter some news Text:")
    else:
        clean_text = clean_text(news)
        vector = vectorizer.transform([clean_text])
        prediction = model.predict(vector)

        if prediction[0] == 1:
            st.success("This news looks REAL")
        else:
            st.error("This news looks FAKE")      
