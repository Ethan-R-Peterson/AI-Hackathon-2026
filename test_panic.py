# test_panic.py
import json
from genai_client import generate_explanation

# Load real transcript
with open("transcript.json") as f:
    segments = json.load(f)

# Example: student clicks panic at 300 seconds
panic_time = 300

explanation = generate_explanation(segments, panic_time)
print("=== Panic Button Explanation ===")
print(explanation)