
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Locate the .env file explicitly
env_path = Path(__file__).resolve().parent / ".env"

# Check whether the file exists
if not env_path.is_file():
    raise FileNotFoundError(".env file could not be found.")

# Load environment variables
load_dotenv(dotenv_path=env_path)

# Retrieve the API key
api_key = os.getenv("OPENAI_API_KEY")

# Check that the API key exists
if not api_key:
    raise ValueError("OpenAI API key not found.")

print("API key loaded successfully.")

# Initialise the OpenAI client
client = OpenAI(api_key=api_key)

# Send a test request
response = client.responses.create(
    model="gpt-6-luna",
    input="Break writing a university essay into three small, manageable steps.",
    max_output_tokens=1000,
    store=False
)

# Display the AI-generated response
print(response.output_text)
