# agents/behavioral_agent.py
# Author: Ayush
# Description: This agent is my "soft skills" analyzer. It's designed to
# read through conversational text and pick out key professional competencies
# without making any biased judgments.

from llm_client import generate_text


def analyze_behavioral_data(conversational_text):
    """
    This function takes a piece of text from an interview and figures out
    what professional skills the candidate is demonstrating.

    Args:
        conversational_text (str): The sample text from the interview.

    Returns:
        A simple string summarizing the findings.
    """
    # I'm telling the AI to act as an objective HR analyst.
    system_prompt = """
    You are an HR analyst. Your task is to extract professional competency keywords from a text.
    You must be objective and only use the text provided.
    """

    # My prompt here is very direct. I found that asking for a simple,
    # comma-separated list is much more reliable than asking for a long paragraph.
    # This keeps the output clean and fast.
    prompt = f"""
    Read the following text. Based ONLY on the actions described, list the professional skills
    demonstrated (like "Collaboration", "Problem-Solving", "Communication", "Mentorship").

    Return the skills as a simple comma-separated list. For example: "Collaboration, Problem-Solving".

    Conversational Text:
    "{conversational_text}"
    """

    print("🤖 Behavioral Agent: Analyzing conversational data...")
    # I'm asking for a 'text' response here since I don't need a complex JSON object.
    analysis = generate_text(prompt, system_prompt=system_prompt, format="text")

    if analysis:
        # Just adding a little header to make the output look nicer in the UI.
        return f"Observed Competencies: {analysis.strip()}"

    # Fallback message if something goes wrong.
    return "Could not generate behavioral analysis."
