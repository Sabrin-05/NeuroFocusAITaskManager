
import streamlit as st
from openai import OpenAIError
from ai_task_breakdown import generate_task_breakdown

st.set_page_config(
    page_title="NeuroFocus",
    layout="centered"
)

st.title("NeuroFocus")
st.subheader("Your AI Task Companion")

st.write(
    "Break overwhelming tasks into smaller, manageable steps."
)

task = st.text_area(
    "What do you need to work on?",
    placeholder="e.g. Complete my university assignment",
    max_chars=1000
)

deadline = st.date_input("When is your deadline?")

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

# Privacy notice
st.caption(
    "When you request a task breakdown, your task, deadline, "
    "energy level and available time are sent to OpenAI. "
    "Please do not include personal or sensitive information."
)

# Generate AI task breakdown
if st.button("Break down my task"):

    if not task.strip():
        st.warning("Please enter a task first.")

    else:
        try:
            with st.spinner("Creating your task breakdown..."):

                breakdown = generate_task_breakdown(
                    task.strip(),
                    deadline,
                    energy,
                    available_time
                )

            st.subheader("Your personalised task breakdown")
            st.markdown(breakdown)

            st.caption(
                "AI-generated suggestions may not always be accurate. "
                "Adapt these steps to suit your needs."
            )

        except (OpenAIError, ValueError):
            st.error(
                "Unable to generate your task breakdown right now. "
                "Please try again later."
            )
