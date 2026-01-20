import streamlit as st
import pandas as pd

st.title("Student Result Management App")

FILE_NAME = "student_results.csv"

try:
    df = pd.read_csv(FILE_NAME)
except:
    df = pd.DataFrame(columns=[
        "Roll No",
        "Name",
        "Maths",
        "Science",
        "English",
        "Total",
        "Percentage",
        "Grade",
    ])    


st.header("Enter Student Marks")

roll_no = st.text_input("Roll No")
name = st.text_input("Student Name")

maths = st.number_input("Maths Marks", min_value=0, max_value=100, step=1)
science = st.number_input("Science Marks", min_value=0, max_value=100, step=1)
english = st.number_input("English Marks", min_value=0, max_value=100, step=1)


if st.button("Calculate Result"):
    total  = maths + science + english
    percentage = (total / 300) * 100
    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "8"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"

    new_data = {
        "Roll No": roll_no,
        "Name": name,
        "Maths": maths,
        "Science": science,
        "English": english,
        "Total": total,
        "Percentage": round(percentage, 2),
        "Grade": grade,
    }             

    df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)

    st.success("Result Saved Successfully!")

    st.header("Calculated Result")
    st.write(f"**Total Marks:** {total}")
    st.write(f"**Percentage:** {round(percentage, 2)}%")
    st.write(f"**Grade:** {grade}")

st.header("Student Result Records")
st.dataframe(df)


st.download_button(
    label="Download Results CSV",
    data=df.to_csv(index=False).encode('utf-8'),
    file_name="student_results.csv",
    mime='text/csv'
)