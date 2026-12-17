

**AI for Civic Solutions Hackathon 2026 (CODELOGIX Solutions)**
# cleanreport
An AI-powered civic tool that analyzes cleaning, rubbish, and sewerage issues, categorizes them as Major or Low Risk, and generates formal complaint reports for authorities.
s

> Prototype only. This is not an official CDA or government system. Nothing is sent to any authority.

## Problem
(Paste your 3-sentence problem statement here.)

## Target users
Residents who want to report waste or sanitation problems but don't know how to write a clear, formal complaint.

## What it does
The user describes a waste or sanitation problem in plain text. The AI:
1. Classifies the problem (category)
2. Rates urgency (Low / Medium / High) with a reason
3. Writes a formal draft complaint
4. Suggests a next step

## How AI is used
Google Gemini (via the `google-genai` library) is prompted to return structured JSON. The AI is used for classification, summarization and text generation.

## Responsible AI
- Clear "prototype, not official" notice on the page
- No personal data is collected or stored
- Empty, too-short or unrelated input is rejected with a helpful message
- Users are told to verify the AI draft before using it
- The AI is told not to invent facts; missing details appear as [Location] / [Date] placeholders

## Run locally
1. Install Python 3.10+
2. `pip install -r requirements.txt`
3. Set your API key:
   - Windows (PowerShell): `$env:GEMINI_API_KEY="your_key_here"`
   - Mac/Linux: `export GEMINI_API_KEY="your_key_here"`
4. `streamlit run app.py`

## Known limitations
- English only
- AI output can be wrong or incomplete
- Does not submit complaints to any real authority
- No photo input, no saved history

## Tools and credits
- Python, Streamlit
- Google Gemini API (google-genai)

## Team
NAME: Dua Abbas
      Maheen Maryam
ROL : CLS-HT-2026-26

