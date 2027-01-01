
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Load the API key from the environment
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)


def generate_task_breakdown(task, deadline, energy, available_time):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OpenAI API key not found.")

    client = OpenAI(
        api_key=api_key,
        timeout=30.0,
        max_retries=0
    )

    # Instructions defining the purpose of the AI
    
    
    instructions = """
    You are NeuroFocus, an accessible academic task planning
    assistant designed to support neurodivergent students.

    Your purpose is to make overwhelming academic tasks
    easier to start and manage.

    Follow these guidelines:
    - Break the task into 3 to 5 manageable steps.
    - Use simple, clear and concise language.
    - Begin each task description with an action verb.
    - Include an estimated duration for each step.
    - Use realistic time ranges rather than exact timings.
    - Clearly communicate that durations are flexible estimates.
    - Break longer activities into smaller work sessions.

    Assign each step one priority:
    - Must: Essential for completing the academic task.
    - Should: Important but flexible.
    - Could: Optional if time and energy allow.

    Prioritisation guidelines:
    - Base priorities on the task requirements and deadline.
    - Do not classify essential academic requirements as optional.
    - Do not force every priority category into the breakdown.
    - Do not invent unnecessary tasks just to include a category.
    - Respect dependencies between tasks.
    - Explain that priorities are suggestions and can be adjusted.

    Additional guidelines:
    - Avoid overwhelming the user with unnecessary information.
    - Adapt recommendations to the user's energy level.
    - Consider the deadline when planning the steps.
    - Recommend one small starting activity that fits
      the user's available time.
    - Prefer an essential task when recommending where to start.
    - Do not assume the entire task must be completed
      within the available time.
    - Use supportive and non-judgmental language.
    - Provide planning assistance rather than completing
      the academic work for the student.
    """



    # Personalise the request using the user's inputs
    
    
    prompt = f"""
    Academic task: {task}
    Deadline: {deadline}
    Current energy level: {energy}
    Available time: {available_time} minutes

    Provide a manageable task breakdown with a priority
    and estimated duration for each step.

    Present each step in the following format:

    **[Priority]** Actionable task description
    (estimated time range).

    Use only Must, Should or Could as priority labels.

    Present the steps in a logical working order.

    Finish with one recommended starting activity that fits
    the user's available time and current energy level.

    Remind the user that priorities and estimated durations
    are flexible suggestions that can be adjusted to suit
    their needs.
    """



    response = client.responses.create(
        model="gpt-6-luna",
        instructions=instructions,
        input=prompt,
        max_output_tokens=1000,
        store=False
    )

    result = response.output_text.strip()

    if response.status != "completed" or not result:
        raise ValueError("An incomplete AI response was received.")

    return result
