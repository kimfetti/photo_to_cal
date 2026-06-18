import streamlit as st
from extract_event import extract_event
from ics_generator import save_ics
import tempfile
import os

# ----------------------------
# State
# ----------------------------
if "event" not in st.session_state:
    st.session_state.event = None

if "file" not in st.session_state:
    st.session_state.file = None

if "image_path" not in st.session_state:
    st.session_state.image_path = None


def reset_app():
    st.session_state.event = None
    st.session_state.file = None
    st.session_state.image_path = None


# ----------------------------
# Page config
# ----------------------------
st.set_page_config(
    page_title="Photo → Calendar",
    page_icon="📅",
    layout="centered"
)

# ----------------------------
# Styling
# ----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #F5F9FC;
}

/* Titles */
h1, h2, h3 {
    color: #0F172A;
}

/* Primary button */
.stButton>button[kind="primary"] {
    background-color: #5D74D9;
    color: white;
    border-radius: 10px;
    padding: 0.6rem 1rem;
    border: none;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton>button:hover[kind="primary"] {
    background-color: #4255A6;
}

/* Secondary button */
.stButton>button[kind="secondary"] {
    background-color: #333232;
    color: white;
    border-radius: 10px;
    padding: 0.6rem 1rem;
    border: none;
    font-weight: 600;
}

.stButton>button:hover[kind="secondary"] {
    background-color: #000000;
}

/* Download button */
.stDownloadButton>button {
    background-color: #5D74D9 !important;
    color: white !important;
    border-radius: 10px;
    padding: 0.6rem 1rem;
    border: none;
    font-weight: 600;
}

.stDownloadButton>button:hover {
    background-color: #4255A6 !important;
}

/* File uploader */
.stFileUploader {
    background-color: white;
    border-radius: 12px;
    padding: 12px;
}

/* Success box */
.stSuccess {
    border-radius: 10px;
}

/* Hide Streamlit chrome */
#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------
st.markdown("""
<h1 style='text-align: center;'>📸 → 📅 Event Extractor</h1>
<p style='text-align: center; color: gray;'>
Turn flyers into calendar events in seconds
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# =========================================================
# UPLOAD
# =========================================================
if st.session_state.image_path is None:

    st.markdown("### 1. Upload your flyer")

    uploaded_file = st.file_uploader("", type=["png", "jpg", "jpeg"])

    if uploaded_file:

        st.session_state.file = uploaded_file

        with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
            tmp.write(uploaded_file.read())
            st.session_state.image_path = tmp.name

        st.rerun()

# =========================================================
# IMAGE (ALWAYS PERSISTENT)
# =========================================================
if st.session_state.image_path:

    st.image(
        st.session_state.image_path,
        caption="Uploaded Flyer",
        use_container_width=True
    )

    if st.session_state.event is None:

        st.markdown("### 2. Extract the event details")

        if st.button("Extract Event", type="primary"):

            with st.spinner("Extracting event details from flyer..."):
                st.session_state.event = extract_event(st.session_state.image_path)

            st.rerun()

# =========================================================
# CARD
# =========================================================
def render_event_card(event):

    start_date = event.get("start_date", "")
    end_date = event.get("end_date", "")
    date_range = start_date if not end_date or start_date == end_date else f"{start_date} → {end_date}"

    start_time = event.get("start_time", "")
    end_time = event.get("end_time", "")
    time_range = start_time if not end_time else f"{start_time} → {end_time}"

    location = event.get("location", "")
    description = event.get("description", "")

    st.markdown(f"### {event.get('title','')}")

    st.markdown(f"""
    **Date:** {date_range}  
    **Time:** {time_range}  
    **Location:** {location}  

    <div style="color:#64748b; font-size:13px; margin-top:10px;">
        {description}
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# RESULT VIEW
# =========================================================
if st.session_state.event is not None:

    event = st.session_state.event
    file = st.session_state.file

    st.success("Event extracted successfully! Ready for your calendar.")

    st.markdown("## 📄 Extracted Event")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Event Summary")
        render_event_card(event)

    with col2:
        with st.expander("View raw data"):
            st.json(event)

    # ----------------------------
    # ICS generation
    # ----------------------------
    base = os.path.splitext(file.name)[0]
    filename = f"{base}.ics"

    save_ics(event, filename)

    st.markdown("### 3. Download calendar file")

    with open(filename, "rb") as f:
        st.download_button(
            "⬇️ Download .ics file",
            data=f,
            file_name=filename,
            mime="text/calendar"
        )

    st.markdown("---")

    if st.button("🔄 Process another flyer", type="secondary"):
        reset_app()
        st.rerun()