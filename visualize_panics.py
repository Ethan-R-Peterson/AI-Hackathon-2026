import json
import math
import matplotlib.pyplot as plt

PANIC_LOG = "panic_log.json"
BIN_SIZE = 30  # seconds per bin (adjust if needed)

with open(PANIC_LOG, "r") as f:
    events = json.load(f)

timestamps = [event["timestamp"] for event in events]

if not timestamps:
    print("No panic data recorded.")
    exit()

max_time = max(timestamps)
num_bins = math.ceil(max_time / BIN_SIZE)

bins = [0] * num_bins

for t in timestamps:
    index = int(t // BIN_SIZE)
    bins[index] += 1

# Convert to 2D format for heatmap-style visualization
heatmap_data = [bins]

plt.figure(figsize=(10, 2))
plt.imshow(heatmap_data, aspect='auto')
plt.yticks([])
plt.xlabel("Lecture Timeline (30s intervals)")
plt.title("Student Confusion Heatmap (Panic Button Press Frequency)")
plt.colorbar(label="Number of Panic Presses")

plt.show()