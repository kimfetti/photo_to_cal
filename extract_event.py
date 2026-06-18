import base64
import mimetypes
from datetime import datetime
import json
from openai import OpenAI

CURRENT_YEAR = datetime.now().year

client = OpenAI()

PROMPT = f"""
You are extracting event information from a flyer.

Return ONLY valid JSON.

Schema:

{{
  "title": "",
  "start_date": "",
  "start_time": "",
  "end_date": "",
  "end_time": "",
  "location": "",
  "description": ""
}}

If the current year is missing, assume {CURRENT_YEAR}.
If other information is missing, return an empty string.

Do not include markdown.
Do not include explanations.

Return dates in YYYY-MM-DD format.
Return times in HH:MM (24-hour) format.

For multi-day events, use the first day as start_date and the last day as end_date.

If multiple events are present, extract only the primary advertised event.

Treat ALL CAPS, spacing issues, and line breaks as formatting noise.
Extract meaning, not formatting.

If no end date is provided, set end_date equal to start_date.
If no end time is provided, leave end_time blank.

If time is not explicitly shown in the flyer, leave start_time and end_time blank.
Do NOT guess or assume default times.

IMPORTANT RULES ABOUT DATES:

- A "rain date", "backup date", "alternate date", or "inclement weather date"
  is NOT part of the main event duration.

- Do NOT use rain dates as start_date or end_date.

- Only extract the primary scheduled event date(s) as the event timing.

- If a rain date is present, include it only in the description field, e.g.:
  "Rain date: June 18, 2026"

- Never infer duration or end_date from rain dates.
"""


def extract_event(image_path):
    with open(image_path, "rb") as f:
        image_b64 = base64.b64encode(f.read()).decode("utf-8")
    
    mime_type, _ = mimetypes.guess_type(image_path)

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": PROMPT},
                    {
                        "type": "input_image",
                        "image_url": f"data:{mime_type};base64,{image_b64}",
                    },
                ],
            }
        ],
    )

    # Save JSON
    result = response.output_text

    # Convert to Python dictionary and return
    return json.loads(result)


# result = extract_event("test_images/tag_sale.png")

# print(result)

# # Optional: convert to Python dict
# event_data = json.loads(result)
# print(event_data)