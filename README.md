Multi-Agent Intelligent Recruitment System
Author: Ayush
This project is my prototype of an AI-powered, multi-agent system designed to automate and enhance the technical recruitment workflow. My goal was to build an intelligent assistant that could handle key tasks from candidate analysis to personalized assessment generation, making the whole process more efficient.

🚀 System Architecture
I decided to build this system on a modular, multi-agent architecture. Each "agent" is a specialized Python module I wrote to handle a specific task. To manage the workflow and create a user interface, I used Streamlit as a central Orchestrator.

Here's how my system flows:

UI (Streamlit): The user (a recruiter, for example) provides a job description and selects one of the candidate profiles I've generated.

Orchestrator (app.py): This is the heart of the application. It manages the flow of data between my agents, making sure everything happens in the right order.

LLM Client (llm_client.py): I created this centralized module to handle all communication with the local Ollama LLM. This way, my code is cleaner, and if I ever want to use a different model, I only have to update this one file.

My AI Agents (/agents):

Market Intelligence Agent: This agent analyzes the simulated market data I created to provide context on sourcing and compensation for a given job role.

Intelligent Candidate Profiler Agent: This is one of the core agents. It parses a candidate's profile, extracts their key skills, assigns confidence scores I designed, and summarizes their career path into a "Talent Intelligence Report."

Adaptive Technical Assessment Designer Agent: This agent uses the Talent Report and the job description to generate a personalized "Assessment Package." I designed it to include technical challenges, a scoring rubric, and a bias mitigation protocol.

Behavioral and Cultural Fit Analyzer Agent: This agent analyzes simulated conversational text to identify themes related to collaboration, communication, and problem-solving.

The entire system is self-contained, runs locally, and uses free, open-source tools, with Ollama serving the LLM.

🛠️ Setup and Installation
Here are the steps to get my project running on your local machine.

Prerequisites:

Python 3.9+

Ollama installed and running.

1. Install Ollama and Pull a Model:

After installing Ollama, you'll need to pull the model I used. I recommend llama3.

ollama pull llama3

Make sure the Ollama application is running in the background.

2. Clone the Repository:

git clone <your-repo-url>
cd intelligent-recruitment-system

3. Set Up a Virtual Environment and Install Dependencies:
I always use a virtual environment to keep my project dependencies clean.

# Create a virtual environment
python -m venv venv

# Activate it
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate

# Install the required packages from the file I created
pip install -r requirements.txt

4. Generate My Synthetic Data:

Run the data generation script I wrote to create the simulated candidate profiles and market data.

python data_generator.py

This will populate the /data directory with the necessary files for the agents to work with.

5. Run the Application:

Launch the Streamlit web application.

streamlit run app.py

Your web browser should open to the local URL (usually http://localhost:8501).

⚖️ My Approach to Ethical Considerations & Bias Mitigation
Building a fair and ethical recruitment tool was a primary consideration for me. Here are the specific steps I took in my design to mitigate algorithmic bias:

Data-Driven, Not Demographic-Driven: I explicitly engineered the prompts for my Candidate Profiler Agent to focus solely on professional and technical data (skills, experience, project outcomes). The agent is instructed to ignore personally identifiable information.

Structured and Objective Assessments: My Assessment Designer Agent is required to generate a clear, objective scoring rubric alongside every technical challenge. My goal here is to ensure that all candidates are evaluated against the same criteria.

Built-in Bias Mitigation Protocol: A key feature I included in the Assessment Package is the "Bias Mitigation Protocol." This provides human evaluators with a checklist of guidelines to ensure a fair process, reminding them to focus on the problem-solving approach and not on presentation style.

Behavioral Analysis on Competencies, Not Personality: For the Behavioral Analyzer Agent, I was very careful with the prompt. It is strictly instructed to identify themes related to professional competencies (e.g., "mentioned collaborative tools"). I explicitly forbid the model from inferring personality traits or sentiment, which can be very biased.

Human-in-the-Loop Design: I designed this system as an assistant, not a replacement, for human recruiters. The final decision-making authority always rests with a person. My AI provides structured insights, but the final judgment is left to human expertise.