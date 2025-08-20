# config.py
# Author: Ayush
# Description: This is my central configuration file. I'm keeping all the important
# settings here so I can easily change them without digging through the other files.

# --- Ollama Settings ---
# I'm using a local Ollama instance to keep this project free and private.
# If I ever change the model, I'll just update it here.
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3"
OLLAMA_TIMEOUT = 120  # Increased this to give the model more time on complex tasks.

# --- Data File Paths ---
# Centralizing all my file paths here to avoid hardcoding them everywhere.
CANDIDATE_DATA_DIR = "data/candidates"
CONVERSATIONAL_DATA_DIR = "data/conversational_data"
MARKET_DATA_PATH = "data/market_data.json"

# --- Data Generation Settings ---
# The job roles I'll use to generate the fake data. It's easy to add more here later.
JOB_ROLES = [
    "Senior Python Developer",
    "Junior Frontend Engineer",
    "DevOps Specialist",
    "AI/ML Engineer"
]
