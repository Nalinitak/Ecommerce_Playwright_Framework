import os
from dotenv import load_dotenv

# Load environment variables from the local .env file into the operating system's environment
load_dotenv()

# Fetch sensitive test credentials from environment variables 
# (Real-world QA practice: Never hardcode passwords or usernames directly in test files!)
USERNAME = os.getenv("APP_USER")
PASSWORD = os.getenv("App_PASSWORD")
BASE_URL = os.getenv("BASE_URL")

