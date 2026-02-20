from flask import Flask, request, jsonify, render_template
import json
import os
from genai_client import generate_explanation

app = Flask(__name__)

PANIC_LOG = "data/panic_log.json"

# -------------------------------------------------
# Save each panic press
# -------------------------------------------------
def log_panic_event(timestamp, student_id):
    os.makedirs("data", exist_ok=True)
    events = []

    if os.path.exists(PANIC_LOG):
        try:
            with open(PANIC_LOG, "r") as f:
                content = f.read().strip()
                if content:
                    events = json.loads(content)
        except Exception as e:
            print("Warning: panic_log.json corrupt. Resetting.", e)
            events = []

    events.append({
        "timestamp": float(timestamp),
        "student_id": student_id
    })

    with open(PANIC_LOG, "w") as f:
        json.dump(events, f, indent=2)

# -------------------------------------------------
# Student View
# -------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/panic", methods=["POST"])
def panic():
    data = request.get_json()
    timestamp = data.get("timestamp")
    student_id = data.get("student_id", "unknown")

    print(f"Panic received from {student_id} at {timestamp}s")

    # Save panic
    log_panic_event(timestamp, student_id)

    # Load transcript for explanation
    with open("static/transcripts/transcript1.json") as f:
        transcript_segments = json.load(f)

    recent_segments = [
        seg for seg in transcript_segments
        if seg["end"] >= timestamp - 90 and seg["start"] <= timestamp
    ]

    try:
        explanation = generate_explanation(recent_segments, timestamp)
    except Exception as e:
        print("Error generating explanation:", e)
        explanation = "Error getting explanation"

    return jsonify({"explanation": explanation})

# -------------------------------------------------
# Professor Dashboard Page
# -------------------------------------------------
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# -------------------------------------------------
# Professor Dashboard Data Endpoint
# -------------------------------------------------
@app.route("/panic_data")
def panic_data():
    if not os.path.exists(PANIC_LOG):
        return jsonify([])
    with open(PANIC_LOG) as f:
        events = json.load(f)
    return jsonify(events)

if __name__ == "__main__":
    app.run(debug=True)