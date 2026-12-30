
import streamlit as st

# Configure the application
st.set_page_config(
    page_title="NeuroFocus",
    layout="centered"
)

# Application heading
st.title("NeuroFocus")
st.subheader("Your AI Task Companion")

st.write("Break overwhelming tasks into smaller, manageable steps.")

# Task input
task = st.text_area(
    "What do you need to work on?",
    placeholder="e.g. Complete my university assignment"
)

# Deadline input
deadline = st.date_input("When is your deadline?")

# Personalisation inputs
st.subheader("Your current capacity")

energy = st.radio(
    "How is your energy level today?",
    ["Low", "Medium", "High"],
    index=1,
    horizontal=True
)

available_time = st.selectbox(
    "How much time do you have available?",
    [5, 15, 30, 60],
    index=1,
    format_func=lambda minutes: f"{minutes} minutes"
)

# Task breakdown button
if st.button("Break down my task"):
    if task.strip():
        st.success("Task received!")
        st.write("Your task:", task)
        st.write("Deadline:", deadline)
        st.write("Energy level:", energy)
        st.write("Available time:", available_time, "minutes")
    else:
        st.warning("Please enter a task first.")
