// Allow deep linking from dashboard like /?t=120
const params = new URLSearchParams(window.location.search);
const startTime = params.get("t");

if (startTime) {
  window.addEventListener("loadedmetadata", () => {
    video.currentTime = parseFloat(startTime);
  });
}

const video = document.getElementById("lecture");
const panicBtn = document.getElementById("panic-btn");
const popup = document.getElementById("popup");

panicBtn.addEventListener("click", async () => {
  const timestamp = video.currentTime;
  popup.innerText = "Loading explanation...";  // show temporary text
  popup.style.display = "block";
  popup.scrollIntoView({ behavior: "smooth", block: "center" });

  try {
    const response = await fetch("/panic", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ timestamp, student_id: "student1" })
    });

    const data = await response.json();
    popup.innerText = data.explanation;
  } catch (err) {
    console.error(err);
    popup.innerText = "Error getting explanation";
  }
});