import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

FILE_NAME = "expenses.csv"

try:
    df = pd.read_csv(FILE_NAME)
    df['Date'] = pd.to_datetime(df['Date'])
except:
    df = pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])

st.title("Expense Tracker App")

st.header("Add Daily Expense")

exp_date = st.date_input("Date", value=date.today())
category = st.selectbox(
    "Category",
    ["Food", "Transport", "Entertainment", "utilities", "Others"]
)
amount = st.number_input("Amount", min_value=0.0, format="%.2f")
description = st.text_input("Description")

if st.button("Add Expense"):
    new_expense = {
        "Date": exp_date,
        "Category": category,
        "Amount": amount,
        "Description": description
    }
    df = pd.concat([df, pd.DataFrame([new_expense])], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)
    st.success("Expense added successfully!")

st.header("All Expenses")
st.dataframe(df)

st.header("Category-wise Expense Analysis")

if not df.empty:
    category_expense = df.groupby("Category")["Amount"].sum()

    fig1, ax1 = plt.subplots()
    category_expense.plot(kind='bar',ax=ax1)
    ax1.set_xlabel("Category")
    ax1.set_ylabel("Amount ($)")
    ax1.set_title("Expenses by Category")
    st.pyplot(fig1)
else:
    st.info("No expenses data available")

st.header("Monthly Expense Summary")

if not df.empty:
    df["Date"] = pd.to_datetime(df["Date"])
    df['Month'] = df["Date"].dt.to_period('M')
    monthly_expense = df.groupby("Month")["Amount"].sum()

    fig2, ax2 = plt.subplots()
    monthly_expense.plot(kind='line', marker='o', ax=ax2)
    ax2.set_xlabel("Month")
    ax2.set_ylabel("Amount ($)")
    ax2.set_title("Monthly Expense Trend")
    st.pyplot(fig2)
else:
    st.info("No expenses data available")


st.download_button(
    label="Download Expense Data as CSV",
    data=df.to_csv(index=False),
    file_name="expenses_data.csv",
    mime="text/csv"
)

