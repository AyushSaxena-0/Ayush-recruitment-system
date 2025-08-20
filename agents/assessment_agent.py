# agents/assessment_agent.py
# Author: Ayush
# Description: This agent is responsible for creating the technical assessments.
# I designed it to be adaptive, so it uses the candidate's profile to generate
# a fair and relevant test, not just a generic one.

from llm_client import generate_text
import json

def create_assessment_package(talent_report, job_description):
    """
    This function generates the whole assessment package. It takes the talent report
    (from the profiler agent) and the job description to create a tailored test.

    Args:
        talent_report (dict): The structured data about the candidate.
        job_description (str): The text of the job description.

    Returns:
        A dictionary containing the full assessment package, or None if it fails.
    """
    system_prompt = """
    You are an expert in designing fair and effective technical assessments for software engineering roles.
    Your task is to create a personalized "Assessment Package" in JSON format based on a candidate's profile
    and a job description.
    """

    # This is the main prompt I engineered. I'm feeding the AI the candidate's report
    # and the job description, and I'm giving it a very strict JSON structure to follow.
    # This ensures I always get the data back in a predictable format that my app can use.
    prompt = f"""
    Based on the following Talent Intelligence Report and Job Description, create a complete Assessment Package.

    Talent Intelligence Report:
    {json.dumps(talent_report, indent=2)}

    Job Description:
    {job_description}

    The assessment should be tailored to the candidate's experience level and key skills.
    The output must be a JSON object with the following structure:
    {{
      "assessment_title": "string (e.g., 'Technical Assessment for Senior Python Developer')",
      "technical_challenges": [
        {{
          "type": "string (e.g., 'Coding Challenge', 'System Design Prompt', 'Code Review Task')",
          "title": "string",
          "prompt": "string (A detailed problem statement for the candidate)"
        }}
      ],
      "evaluation_framework": {{
        "scoring_rubric": [
          {{ "criteria": "Problem-Solving Approach", "weight": "40%" }},
          {{ "criteria": "Code Quality and Best Practices", "weight": "30%" }},
          {{ "criteria": "Technical Communication", "weight": "30%" }}
        ],
        "notes": "string (Additional notes for the evaluator)"
      }},
      "bias_mitigation_protocol": [
        "Evaluate the solution based on the pre-defined rubric, not on the candidate's presentation style.",
        "Focus on the candidate's problem-solving process, not just the final answer.",
        "Ensure all candidates for the same role receive assessments of equivalent difficulty and are scored with the same rubric."
      ]
    }}

    Generate 2 appropriate technical challenges.
    """

    print("🤖 Assessment Agent: Designing a personalized assessment...")
    assessment = generate_text(prompt, system_prompt=system_prompt, format="json")
    return assessment
