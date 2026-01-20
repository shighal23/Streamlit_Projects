import streamlit as st
import time

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Kolkata", "Delhi", "Chennai"],
        "answer": "Delhi"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["Python", "Java", "C++", "Ruby"],
        "answer": "Python"
    },
    {
        "question": "HTML is used for?",
        "options": ["Styling", "Structuring", "Scripting", "Database"],
        "answer": "Structuring"
    }
]

TIME_LIMIT = 20

if "q_index" not in st.session_state:
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.start_time = time.time()

st.title("Online Quiz App")
    
elapsed_time = int(time.time() - st.session_state.start_time)
remaining_time = TIME_LIMIT - elapsed_time

st.write(f" Time Left: **{remaining_time} seconds**")


if st.session_state.q_index < len(questions):

    q = questions[st.session_state.q_index]

    st.subheader(q["question"])

    user_answer = st.radio(
        "Choose your answer:",
        q["options"],
        key=st.session_state.q_index
    )

    if "remaining" not in st.session_state:
        st.session_state.remaining = TIME_LIMIT                

    if st.session_state.remaining <= 0:
        st.session_state.q_index += 1
        st.session_state.start_time = time.time()
        st.rerun()

    if st.button("Next"):
        if user_answer == q["answer"]:
            st.session_state.score += 1

        st.session_state.q_index += 1
        st.session_state.start_time = time.time()
        st.rerun()

else:

    st.subheader("Quiz Completed!")
    st.write(f"Your Score: **{st.session_state.score} / {len(questions)}**")

    if st.button("Restart Quiz"):
        st.session_state.q_index = 0
        st.session_state.score = 0
        st.session_state.start_time = time.time()
        st.rerun()                
            