import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

# Streamlit App UI
st.title("🗣️ Text to Voice Generator")
text_input = st.text_area("Enter text to convert to speech")

if st.button("Generate Voice"):
    if not ELEVENLABS_API_KEY:
        st.error("Missing ElevenLabs API Key. Please check your .env file.")
    elif not text_input.strip():
        st.warning("Please enter some text.")
    else:
        # ElevenLabs voice ID (Rachel)
        voice_id = "21m00Tcm4TlvDq8ikWAM"
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

        headers = {
            "xi-api-key": ELEVENLABS_API_KEY,
            "Content-Type": "application/json"
        }

        body = {
            "text": text_input,
            "voice_settings": {
                "stability": 0.75,
                "similarity_boost": 0.75
            }
        }

        with st.spinner("Generating audio..."):
            response = requests.post(url, headers=headers, json=body)

            if response.status_code == 200:
                audio_path = "output.mp3"
                with open(audio_path, "wb") as f:
                    f.write(response.content)
                st.audio(audio_path, format="audio/mp3")
                st.success("✅ Conversion successful!")
                with open(audio_path, "rb") as f:
                    st.download_button("Download Audio", f, file_name="speech.mp3")
            else:
                st.error(f"❌ Error: {response.status_code} - {response.text}")
