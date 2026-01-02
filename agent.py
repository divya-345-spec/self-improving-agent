import json
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
# Read model selected from UI

try:
    with open("model.txt", "r") as f:
        MODEL_NAME = f.read().strip()
except FileNotFoundError:
    MODEL_NAME = "tinyllama"

SYSTEM_PROMPT = """
You are a helpful AI assistant.

Rules:
- Answer the task directly
- Be clear and concise
- Do NOT acknowledge the task
- Do NOT say you are ready
"""

def main():
    # Read task from UI
    with open("task_input.txt", "r", encoding="utf-8") as f:
        task = f.read().strip()

    prompt = f"""
SYSTEM:
{SYSTEM_PROMPT}

USER TASK:
{task}

Return the best possible answer.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    result_text = response.json().get("response", "").strip()

    output_data = {
        "output": result_text,
        "improvements_applied": [],
        "performance_notes": "Generated using local Ollama model."
    }

    # Save output for Streamlit UI
    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2)

    print("Agent completed successfully.")

if __name__ == "__main__":
    main()
