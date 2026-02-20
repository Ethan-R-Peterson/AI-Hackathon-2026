HOW TO RUN:

1. Download a lecture as a .mp4 file and save into project directory

2. Run **make_transcript.py** with .mp4 file subbed in for: **result = model.transcribe("test_video1.mp4")**

3. Rename all instances of lecture1.mp4 to YOUR .mp4 file.

4. Install requirements.txt

5. Run **rm data/panic_log.json**

6. Run **python3 server.py** and paste the resulting http address into your browser

7. Done! Play the video, select the "Panic" button for an AI review of the last 90 seconds of lecture/video, select "Go to Dashboard" to view student confusion visualization
