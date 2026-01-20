import streamlit as st

st.title("Simple Calculator")

st.write("Enter two numbers and choose an operaton")

num1 = st.number_input("First Number", value=0)
num2 = st.number_input("Second Number", value=0)

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("Add"):
        st.success(f"The sum is: {num1 + num2}")

with col2:
    if st.button("Subtract"):
        st.success(f"The difference is: {num1 - num2}")

with col3:
    if st.button("Multiply"):
        st.success(f"The product is: {num1 * num2}")

with col4:
    if st.button("Divide"):
        if num2 != 0:
            st.success(f"The quotient is: {num1 / num2}")
        else:
            st.error("Error: Division by zero is not allowed.")

            

                        