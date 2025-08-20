# agents/market_agent.py
# Author: Ayush
# Description: This agent is my market analyst. Its job is to look at the
# simulated market data I created and provide some quick insights for a specific role.

from llm_client import generate_text
import json

def get_market_insights(job_role, market_data):
    """
    This function generates the market summary. It takes the job role and the
    market data I loaded in the main app.

    Args:
        job_role (str): The job role I want to get insights for.
        market_data (dict): The pre-loaded market data.

    Returns:
        A string containing the market summary, or an error message.
    """
    # First, a quick check to make sure I have data for the selected role.
    if job_role not in market_data:
        return f"No market data available for the role: {job_role}"

    role_data = market_data[job_role]

    # I'm instructing the AI to act as a talent market analyst.
    system_prompt = """
    You are a talent market analyst. Your task is to summarize market data for a specific job role
    and provide recommendations for sourcing channels.
    """

    # My prompt here is pretty straightforward. I'm just giving the AI the data
    # and asking it to summarize it and give some recommendations.
    prompt = f"""
    Based on the following market data for the role of "{job_role}", please generate a concise summary report.
    Include a recommendation for the top 2-3 optimal sourcing channels.

    Market Data:
    {json.dumps(role_data, indent=2)}

    Provide the output in plain text.
    """

    print("🤖 Market Agent: Generating market intelligence summary...")
    # I wrapped this in a try/except block to make it more robust, just in case
    # the API call fails for some reason.
    try:
        insights = generate_text(prompt, system_prompt=system_prompt, format="text")
        if not insights:
            # This handles cases where the LLM just returns an empty string.
            return "Market Agent Error: Received an empty response from the LLM."
        return insights
    except Exception as e:
        # This will catch any other unexpected errors during the process.
        print(f"[Market Agent ERROR] An unexpected error occurred: {e}")
        return f"Market Agent Error: Could not generate insights due to an exception: {e}"
