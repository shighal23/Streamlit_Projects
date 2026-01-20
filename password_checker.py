import streamlit as st
import re

st.title("Password Strength Checker")

st.write("Enter a password to check its strength")

password = st.text_input("Password", type="password")
def check_strength(pwd):
    suggestions = []
    strength = "weak"

    if len(pwd) < 8:
        suggestions.append("Password should be at Least 8 characters Long.")

    if not re.search(r"[A-Z]", pwd):
        suggestions.append("Include at Least One Uppercase Letter.")

    if not re.search(r"[a-z]", pwd):
        suggestions.append("Include at Least One Lowercase Letter.")

    if not re.search(r"[0-9]", pwd):
        suggestions.append("Include at Least One Digit.")

    if not re.search(r"[!@#$%^&*()_+]", pwd):
        suggestions.append("Include at Least One Special Character (!@#$%^&*()_+).")

    if len(suggestions) == 0:
        strength = "strong"
    elif len(suggestions) <= 2:
        strength = "medium"

    return strength, suggestions

if st.button("Check Strength"):
    if password == "":
        st.warning("Please enter a password.")
    else:
        strength, tips = check_strength(password)

        if strength == "Weak":
            st.error("Password Strength: Weak")
        elif strength == "Medium":
            st.warning("Strength: Medium")
        else:
            st.success("Strength: Strong")

        if tips:
            st.subheader("Suggestions to Improve Password Strength:")
            for tip in tips:
                st.write(f"*", tip)
                            



