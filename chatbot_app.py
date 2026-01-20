import streamlit as st
import datetime


st.set_page_config(page_title="Chatbot App", page_icon="🤖")

st.title("Simple Chatbot")
st.write("Ask me anything!")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

def chatbot_reply(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello!  How can I help you?"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking"

    elif "your name" in user_input:
        return "I'm a simple Python chatbot"

    elif "time" in user_input:
        return f"Current time is {datetime.datetime.now().strftime('%H:%M:%S')}"

    elif "python" in user_input:
        return "Python is a powerful and easy programming language"

    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a nice day"

    else:
        return "Sorry I didn't understand that."
    

user_message = st.text_input("You:")

if st.button("Send"):
    if user_message.strip() != "":
        bot_response = chatbot_reply(user_message)

        st.session_state.chat_history.append(("You", user_message))
        st.session_state.chat_history.append(("Bot", bot_response))

st.subheader("Chat History")

for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"**You:** {message}")
    else:
        st.markdown(f"**Bot:** {message}")    
        