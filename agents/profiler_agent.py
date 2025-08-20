# agents/profiler_agent.py
# Author: Ayush
# Description: This is the first and one of the most important agents in my system.
# Its job is to act like an expert recruiter, reading a candidate's profile
# and turning it into a structured, useful "Talent Intelligence Report".

from llm_client import generate_text
import json

def create_talent_report(candidate_data):
    """
    This function takes the raw candidate data and uses the LLM to analyze it.

    Args:
        candidate_data (dict): The candidate's profile, loaded from one of my JSON files.

    Returns:
        A dictionary containing the structured report, or None if it fails.
    """
    # Here, I'm telling the AI to take on the persona of an expert recruiter.
    # This helps guide its analysis to be more relevant.
    system_prompt = """
    You are an expert technical recruiter and talent analyst. Your task is to analyze a candidate's
    profile and produce a structured "Talent Intelligence Report" in JSON format.
    """

    # This is the core prompt I engineered for this agent. I'm giving the AI the raw data
    # and a very specific JSON structure to follow for its output. This is key to making
    # the system reliable, as I can always count on getting the data back in this format.
    prompt = f"""
    Please analyze the following candidate profile and generate a Talent Intelligence Report.

    Candidate Profile:
    {json.dumps(candidate_data, indent=2)}

    The report must be a JSON object with the following structure:
    {{
      "candidate_name": "string",
      "role_title": "string",
      "key_skills": [
        {{
          "skill": "string",
          "confidence_score": "float (0.0 to 1.0, representing how strongly the profile supports this skill)"
        }}
      ],
      "career_progression_summary": "A concise, 2-3 sentence summary of the candidate's career trajectory and growth.",
      "overall_assessment": "A brief overall assessment of the candidate's fit based ONLY on the provided profile."
    }}

    Assign confidence scores based on how frequently and prominently a skill is mentioned in their experience and projects.
    For example, a skill listed in multiple job titles and projects should have a higher score.
    """

    print("🤖 Profiler Agent: Generating Talent Intelligence Report...")
    # I'm calling my llm_client here and specifically asking for a JSON response.
    report = generate_text(prompt, system_prompt=system_prompt, format="json")
    return report
