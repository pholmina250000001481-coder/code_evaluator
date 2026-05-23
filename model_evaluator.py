import base64
import requests
import json
import sys

# Using the modern chat endpoint for better prompt/instruction handling
OLLAMA_ENDPOINT = "http://localhost:11434/api/chat"
MODEL_NAME = "llava-code-eval"  

def encode_image_to_base64(image_path):
    """Encodes an image file to base64 string."""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

def query_gemma3_code_evaluator(image_path):
    image_base64 = encode_image_to_base64(image_path)

    # 1. Separate instructions from user data using the Chat API structure
    messages = [
        {
            "role": "system",
            "content": (
                "You are an automated code quality grading assistant. Analyze the image of the code layout. "
                "You must return a JSON object with the following keys:\n"
                "- 'detected_language': (C, C++, or C#)\n"
                "- 'formatting_score': (1 to 5 scale)\n"
                "- 'cleanliness_score': (1 to 5 scale)\n"
                "- 'assigned_grade': (A, B, C, D, or F)\n"
                "- 'justification': (A brief paragraph explaining your evaluation)\n\n"
                "Do not include any conversational text or markdown code blocks outside of the raw JSON."
            )
        },
        {
            "role": "user",
            "content": "Evaluate this student code screenshot submission for cleanliness and layout structure.",
            "images": [image_base64]
        }
    ]

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
        "format": "json"  # <-- CRITICAL: Forces Ollama to output valid JSON
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        result = response.json()
        
        # Extract the text content inside the chat message response
        raw_message = result.get("message", {}).get("content", "{}")
        return raw_message

    except requests.RequestException as e:
        return f"Request failed: {e}"

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python app.py <image_path>")
        sys.exit(1)

    image_path = sys.argv[1]
    raw_json_response = query_gemma3_code_evaluator(image_path)
    
    print("=== Direct HTTP Insights Extracted ===")
    try:
        # Parse the string into a real Python dictionary to verify it works!
        parsed_data = json.loads(raw_json_response)
        print(json.dumps(parsed_data, indent=4))
        
        # Now your program can easily make decisions based on the data:
        if parsed_data.get("assigned_grade") in ["D", "F"]:
            print("\n⚠️ ACTION REQUIRED: Flagged for mandatory tutoring review.")
            
    except json.JSONDecodeError:
        print("Failed to parse JSON. Raw output received:")
        print(raw_json_response)