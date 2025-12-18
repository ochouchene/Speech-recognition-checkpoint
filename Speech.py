import streamlit as st
import speech_recognition as sr

# Initialize recognizer
recognizer = sr.Recognizer()

# App title
st.title("Speech Recognition App")

st.markdown("Configure your speech recognition settings below.")

# -------------------------
# User Settings
# -------------------------

api_choice = st.selectbox(
    "Choose Speech Recognition API",
    ["Google", "Sphinx (Offline)"]
)

language = st.selectbox(
    "Select Language",
    [
        "English (US)",
        "English (UK)",
        "French",
        "Arabic"
    ]
)

language_codes = {
    "English (US)": "en-US",
    "English (UK)": "en-GB",
    "French": "fr-FR",
    "Arabic": "ar-TN"
}

language_code = language_codes[language]

# -------------------------
# Session State
# -------------------------

if "paused" not in st.session_state:
    st.session_state.paused = False