import whisper
import json

# Load model (base is fast and good enough)
model = whisper.load_model("base")

# Transcribe with timestamps
result = model.transcribe("test_video1.mp4")

# Extract only the aligned segments we care about
segments = [
    {
        "start": seg["start"],
        "end": seg["end"],
        "text": seg["text"].strip()
    }
    for seg in result["segments"]
]

# Save clean format
with open("transcript.json", "w") as f:
    json.dump(segments, f, indent=2)

print(f"Saved {len(segments)} segments to transcript.json")