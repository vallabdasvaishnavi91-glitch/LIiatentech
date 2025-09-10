import streamlit as st
from utils import init_tts, generate_audio, rewrite_text_with_tone

# Streamlit page setup
st.set_page_config(page_title="EchoVerse – AI Audiobook Generator", layout="centered")
st.title("🎧 EchoVerse – AI-Powered Audiobook Generator")

# Sidebar for IBM API credentials
st.sidebar.header("🔐 IBM Watson TTS Credentials")
tts_api_key = st.sidebar.text_input("Enter your IBM TTS API Key", type="password")
tts_url = st.sidebar.text_input("Enter your IBM TTS URL")

# Text input section
st.header("📜 Input Your Text")
text_input = st.text_area("Paste your text here 👇", height=200)
uploaded_file = st.file_uploader("Or upload a `.txt` file", type=["txt"])

# Load uploaded file content
if uploaded_file is not None:
    try:
        text_input = uploaded_file.read().decode("utf-8")
    except Exception as e:
        st.error("❌ Error reading file. Please upload a valid .txt file.")

# Tone selection
tone = st.selectbox("🎭 Select the Tone for Rewriting", ["Neutral", "Suspenseful", "Inspiring"])

# Voice selection
voice_map = {
    "Allison (Female)": "en-US_AllisonV3Voice",
    "Michael (Male)": "en-US_MichaelV3Voice",
    "Lisa (Female)": "en-US_LisaV3Voice"
}
voice_choice = st.selectbox("🗣️ Choose a Voice for Narration", list(voice_map.keys()))
selected_voice = voice_map[voice_choice]

# Rewrite + Generate audio button
if st.button("🚀 Rewrite & Generate Audiobook"):
    if not text_input:
        st.warning("⚠️ Please enter or upload some text.")
    elif not tts_api_key or not tts_url:
        st.warning("⚠️ Please provide your IBM Text-to-Speech API credentials in the sidebar.")
    else:
        # Rewrite text using mock Watsonx function
        with st.spinner("Rewriting text to match the selected tone..."):
            rewritten_text = rewrite_text_with_tone(text_input, tone)

        # Display original vs rewritten text side by side
        st.subheader("📑 Original vs. Rewritten Text")
        col1, col2 = st.columns(2)
        with col1:
            st.text_area("Original Text", text_input, height=250)
        with col2:
            st.text_area(f"{tone} Version", rewritten_text, height=250)

        # Generate and play audio
        with st.spinner("🎙️ Generating audio narration..."):
            try:
                tts = init_tts(tts_api_key, tts_url)
                audio_content = generate_audio(tts, rewritten_text, selected_voice)

                audio_file_path = "echoverse_output.mp3"
                with open(audio_file_path, "wb") as f:
                    f.write(audio_content)

                st.success("✅ Audio narration successfully created!")
                st.audio(audio_file_path, format="audio/mp3")
                st.download_button(
                    label="⬇️ Download MP3",
                    data=audio_content,
                    file_name="echoverse_output.mp3",
                    mime="audio/mpeg"
                )
            except Exception as e:
                st.error(f"❌ Audio generation failed: {e}")
