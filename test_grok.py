# test_grok.py
from genai_client import generate_explanation

# Example test: simple text
dummy_transcript = [
    {"start": 0, "end": 10, "text": "Welcome to the lecture."},
    {"start": 10, "end": 20, "text": "Today we will discuss AI in education."},
    {"start": 20, "end": 30, "text": "First, let's talk about models like Grok-4."}
]

panic_time = 25  # simulate a panic at 25 seconds

explanation = generate_explanation(dummy_transcript, panic_time)
print("=== Grok-4 Test Explanation ===")
print(explanation)