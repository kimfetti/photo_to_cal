# 📸 → 📅 Photo to Calendar Event Extractor

Turn event flyers or photos into structured calendar events and downloadable `.ics` files.

This app uses AI to extract event details from an image (flyer, poster, or screenshot) and converts them into calendar-ready events compatible with Google Calendar, Apple Calendar, and Outlook.

---

## ✨ Features

- Upload an event flyer (PNG, JPG, JPEG)
- AI extracts structured event details:
  - Title
  - Date / time
  - Location
  - Description
- Handles:
  - Multi-day events
  - Missing end times (auto duration fallback)
  - Rain dates (ignored for scheduling)
- Generates downloadable `.ics` calendar file
- Clean Streamlit UI with instant preview

---

## 🧠 How it works

1. Upload an image of an event flyer
2. The image is sent to an LLM for structured extraction
3. The output is converted into a Python dictionary
4. The dictionary is transformed into an `.ics` calendar event
5. Download and import into your calendar app

---

## 🖥️ Demo UI

Built with **Streamlit**, featuring:
- Live image preview
- Extracted event summary card
- Expandable raw JSON view
- One-click `.ics` download
- Reset workflow for multiple uploads

---

## 📦 Tech Stack

- Python
- Streamlit
- OpenAI API (vision + structured extraction)
- `ics` Python library
- tempfile / local file handling

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/your-username/photo-to-calendar.git
cd photo-to-calendar
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

Mac/Linux:
```
source .venv/bin/activate
```

Windows:
```
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add environment variables

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

### 5. Run the app

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
app.py               # Streamlit UI
extract_event.py     # AI extraction logic
ics_generator.py     # .ics file creation
test_images/         # sample flyers
README.md
```
---

## ⚙️ Key Design Decisions

- Structured JSON output for reliable parsing
- Default duration when end time is missing
- Rain dates excluded from scheduling
- Session state used to persist workflow
- Temporary files used for image handling

---

## ⚠️ Limitations

- Best with clean flyers
- Complex layouts may reduce accuracy
- Requires OpenAI API key
- No database or storage layer

---

## 🔒 Privacy

Uploaded images are processed only for event extraction.
Do not upload sensitive documents.

---

## 💡 Future Improvements

- Drag-and-drop upload
- Multi-event detection
- Google Calendar integration
- OCR fallback
- Improved UI cards

---

## 👩‍💻 Author

Built by Kimberly Fessel (+ChatGPT)
