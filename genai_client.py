# genai_client.py
import json
import oci
from oci.generative_ai_inference.models import (
    ChatDetails,
    GenericChatRequest,
    Message,
    TextContent,
    OnDemandServingMode,
    BaseChatRequest
)

config = oci.config.from_file("~/.oci/config", "DEFAULT")

endpoint = "https://inference.generativeai.us-ashburn-1.oci.oraclecloud.com"
client = oci.generative_ai_inference.GenerativeAiInferenceClient(
    config=config, service_endpoint=endpoint
)

MODEL_OCID = "ocid1.generativeaimodel.oc1.iad.amaaaaaask7dceyaldmhg25is4nouena4oa2pj4nvwgfeempo4syiaazukia"

# Load FULL transcript once 
with open("static/transcripts/transcript1.json") as f:
    FULL_TRANSCRIPT = json.load(f)

FULL_TEXT = " ".join(seg["text"] for seg in FULL_TRANSCRIPT)


def generate_explanation(transcript_segments, panic_time, window=90):
    """
    Use full lecture as context but explain only the recent window.
    """

    # Get 90-second slice
    recent = [
        seg for seg in transcript_segments
        if seg["end"] >= panic_time - window and seg["start"] <= panic_time
    ]

    if not recent:
        return "No transcript content found near this timestamp."

    focus_text = " ".join(seg["text"] for seg in recent)

    # Structured prompt 
    prompt = f"""
You are an assistant helping a student who pressed a panic button during a lecture.

Below is the FULL LECTURE TRANSCRIPT for background understanding:
---------------------
{FULL_TEXT}
---------------------

The student became confused at this specific moment:
---------------------
{focus_text}
---------------------

Explain ONLY this moment.
Do NOT summarize the lecture.
Use the broader transcript only if needed for clarity.

Limit to TWO paragraphs maximum.
Be clear, direct, and instructional.
"""

    chat_detail = ChatDetails()
    chat_detail.serving_mode = OnDemandServingMode(model_id=MODEL_OCID)
    chat_detail.compartment_id = config["tenancy"]

    content = TextContent()
    content.text = prompt

    message = Message()
    message.role = "USER"
    message.content = [content]

    chat_request = GenericChatRequest()
    chat_request.api_format = BaseChatRequest.API_FORMAT_GENERIC
    chat_request.messages = [message]
    chat_request.max_tokens = 300  
    chat_request.temperature = 0.3 
    chat_request.top_p = 1
    chat_request.top_k = 0

    chat_detail.chat_request = chat_request

    response = client.chat(chat_detail)

    chat_result = response.data
    chat_response = chat_result.chat_response

    return chat_response.choices[0].message.content[0].text