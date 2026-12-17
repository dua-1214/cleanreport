import json
import os

import streamlit as st
from google import genai

# ---------- Settings ----------
MODEL = "gemini-2.5-flash"  # if this name gives an error, check Google AI Studio for the current free model name
MIN_LENGTH = 15

PROMPT = """You are an assistant that helps citizens write waste and sanitation complaints.

A citizen wrote this problem description:
\"\"\"{text}\"\"\"

Reply ONLY with a JSON object (no extra text, no markdown) with these keys:
- "is_relevant": true if the text describes a waste, garbage, drainage, sewage or sanitation problem; otherwise false
- "category": one of ["Uncollected garbage", "Overflowing drain or sewage", "Illegal dumping", "Dead animal", "Public toilet or cleanliness", "Other sanitation issue"]
- "urgency": one of ["Low", "Medium", "High"]
- "urgency_reason": one short sentence explaining the urgency
- "complaint": a polite, formal complaint (4-6 sentences) addressed to "The Concerned Municipal Authority". Use ONLY facts given by the citizen. Do not invent names, dates or numbers. Use [Location] or [Date] placeholders if missing.
- "next_step": one short sentence on what the citizen should do next

If is_relevant is false, set the other fields to empty strings."""


# ---------- Helpers ----------
def get_api_key():
    key = os.environ.get("GEMINI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None


def analyze(text, api_key):
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPT.format(text=text),
        config={"response_mime_type": "application/json"},
    )
    raw = response.text.strip().replace("```json", "").replace("```", "").strip()
    return json.loads(raw)


# ---------- Page ----------
st.set_page_config(page_title="CleanReport", page_icon="🧹")

st.title("🧹 CleanReport")
st.caption("Turn a waste or sanitation problem into a clear, formal complaint.")

st.warning(
    "Prototype for the AI for Civic Solutions Hackathon 2026. "
    "This is NOT an official CDA or government system, and nothing is sent to any authority."
)

st.info("Please do not enter personal information (names, phone numbers, CNIC). Nothing you type is saved.")

text = st.text_area(
    "Describe the problem",
    height=150,
    placeholder="Example: Garbage pile near the market in G-9 has not been collected for 4 days and is smelling bad.",
)

if st.button("Generate report", type="primary"):
    api_key = get_api_key()

    if not api_key:
        st.error("API key not found. Set GEMINI_API_KEY (see README).")
    elif len(text.strip()) < MIN_LENGTH:
        st.error("Please add more details about the problem (what, where, and for how long).")
    else:
        with st.spinner("Analyzing..."):
            try:
                result = analyze(text.strip(), api_key)
            except Exception:
                result = None
                st.error("Something went wrong while contacting the AI service. Please try again.")

        if result is not None:
            if not result.get("is_relevant"):
                st.error(
                    "I couldn't recognize a waste or sanitation problem in this text. "
                    "Please describe the issue with more details."
                )
            else:
                col1, col2 = st.columns(2)
                col1.metric("Category", result["category"])
                col2.metric("Urgency", result["urgency"])
                st.write(f"**Why:** {result['urgency_reason']}")

                st.subheader("Draft complaint")
                st.text_area("You can copy and edit this", result["complaint"], height=220)

                st.subheader("Suggested next step")
                st.write(result["next_step"])

                st.caption(
                    "⚠️ AI-generated draft. Please check it for accuracy and fill in the [Location]/[Date] "
                    "placeholders before sending anything."
                )
