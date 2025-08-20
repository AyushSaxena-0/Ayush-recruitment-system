# llm_client.py
# Author: Ayush
# Description: This is the central hub for all communication with the Ollama API.
# I've built this to keep all the LLM logic in one place, so if I ever want to
# switch to a different model or service, I only have to change this file.
# Also added a simple retry mechanism to make the app more robust.

import requests
import json
import time
from config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_TIMEOUT


def generate_text(prompt, system_prompt=None, format="json", retries=3):
    """
    Handles the actual call to the Ollama API. It's set up to retry a few times
    if it fails or gets an empty response, which seems to happen occasionally.

    Args:
        prompt (str): The user prompt for the model.
        system_prompt (str, optional): A system-level instruction to guide the AI's behavior.
        format (str, optional): Can be 'json' or 'text'. I need this to get structured data back.
        retries (int, optional): How many times to try again before giving up.

    Returns:
        A dictionary if I asked for JSON, or just a string for plain text.
        If it completely fails, it returns None.
    """
    url = f"{OLLAMA_BASE_URL}/api/generate"

    # This is the data packet I'm sending to the Ollama server.
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
    }

    # The Ollama API is a bit particular. It's better to only add the 'format' key
    # when I'm specifically asking for JSON. If it's not there, it defaults to text.
    if format == "json":
        payload["format"] = "json"

    if system_prompt:
        payload["system"] = system_prompt

    # Simple loop to handle retries.
    for attempt in range(retries):
        try:
            response = requests.post(url, json=payload, timeout=OLLAMA_TIMEOUT)
            response.raise_for_status()  # This will error out on bad responses like 404 or 500.

            model_response_str = response.json().get("response", "").strip()

            # Sometimes the model just returns an empty string. If so, I'll wait a sec and try again.
            if not model_response_str:
                print(f"[LLM Client WARNING] Attempt {attempt + 1}: Got an empty response. Retrying...")
                time.sleep(2)
                continue

            # If I asked for JSON, I need to parse it.
            if format == "json":
                # The model sometimes wraps its JSON output in markdown backticks, so I'll clean that up.
                cleaned_response = model_response_str.replace("```json", "").replace("```", "").strip()
                return json.loads(cleaned_response)
            else:
                # Otherwise, just return the plain text.
                return model_response_str

        except requests.exceptions.RequestException as e:
            print(f"[LLM Client ERROR] Attempt {attempt + 1}: Couldn't connect to Ollama: {e}")
            time.sleep(2)
        except json.JSONDecodeError as e:
            print(f"[LLM Client ERROR] Attempt {attempt + 1}: The model's JSON was invalid: {e}")
            print(f"Raw response I got: {model_response_str}")
            time.sleep(2)

    print(f"[LLM Client ERROR] Giving up after {retries} attempts.")
    return None
