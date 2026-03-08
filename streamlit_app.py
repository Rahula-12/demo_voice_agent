import streamlit as st
import asyncio
from bot import VoiceComputerAgent
from streamlit_webrtc import webrtc_streamer, WebRtcMode
import numpy as np

st.set_page_config(page_title="Gemini Voice Computer Bot", layout="wide")

st.title("🤖 Gemini Voice-Assisted Computer")

if "agent" not in st.session_state:
    st.session_state.agent = VoiceComputerAgent()

col1, col2 = st.columns([2, 1])

with col1:
    st.header("🖥️ Agent View")
    screenshot_placeholder = st.empty()
    # Placeholder for agent's screen
    screenshot_placeholder.image("https://via.placeholder.com/1280x720.png?text=Waiting+for+Agent...")

with col2:
    st.header("🎙️ Voice Interaction")
    
    # Simple WebSocket/WebRTC audio handler (Conceptual)
    webrtc_ctx = webrtc_streamer(
        key="gemini-live",
        mode=WebRtcMode.SENDONLY,
        rtc_configuration={"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]},
        media_stream_constraints={"video": False, "audio": True},
    )

    st.subheader("Transcript")
    st.text_area("Live Transcript...", height=200)

    if st.button("Manual Screenshot Test"):
        # Placeholder for manual trigger
        st.write("Triggering agent...")

async def update_view():
    while True:
        # Loop to update screenshot placeholder
        await asyncio.sleep(1)

if __name__ == "__main__":
    st.info("Ensure GEMINI_API_KEY is set in your environment.")
