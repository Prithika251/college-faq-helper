
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("AI_API_KEY")

if not api_key:
    print("No API key found.")
    print("Running in safe no-key mode.")
else:
    print("API key found.")
