import streamlit as st
import os

FILE_NAME = "tasks.txt"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            tasks = [line.strip() for line in file.readlines()]
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

if "Completed" not in st.session_state:
    st.session_state.Completed = []

st.title("Todo App")

st.header("Add a new task")
new_task = st.text_input("Task Description")

if st.button("Add Task"):
    if new_task:
        st.session_state.tasks.append(new_task)
        save_tasks(st.session_state.tasks)
        st.success("Task added successfully!")
    else:
        st.warning("Task cannot be empty.")

st.header("Your Tasks")

if not st.session_state.tasks:
    st.info("No tasks available. Please add a task.")
else:
    for i, task in enumerate(st.session_state.tasks):
        col1, col2, col3 = st.columns([8, 1, 1])

        with col1:
            done = st.checkbox(task, key=f"task_{i}")
            if done:
                st.session_state.completed.add(task)

        with col2:
            if st.button("Delete", key=f"delete_{i}"):
                st.session_state.tasks.pop(i)
                save_tasks(st.session_state.tasks)
                st.rerun()

        with col3:
            if "completed" not in st.session_state:
                st.session_state.completed = set()

save_tasks(st.session_state.tasks)                

                



                         


