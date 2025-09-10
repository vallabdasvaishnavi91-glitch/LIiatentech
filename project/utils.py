from ibm_watson import TextToSpeechV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator

# ✅ Initialize IBM Watson TTS service
def init_tts(api_key, url):
    authenticator = IAMAuthenticator(api_key)
    tts = TextToSpeechV1(authenticator=authenticator)
    tts.set_service_url(url)
    return tts

# ✅ Generate audio (MP3) from rewritten text using IBM Watson TTS
def generate_audio(tts, text, voice='en-US_AllisonV3Voice'):
    response = tts.synthesize(
        text=text,
        voice=voice,
        accept='audio/mp3'
    ).get_result()
    return response.content

# ✅ Mock rewrite function (simulating Watsonx tone adaptation)
def rewrite_text_with_tone(text, tone):
    tone_prompts = {
        "Neutral": "Rewrite the following text in a neutral tone:",
        "Suspenseful": "Rewrite the following text to make it more suspenseful:",
        "Inspiring": "Rewrite the following text in an inspiring and motivational tone:"
    }

    prompt = tone_prompts.get(tone, "Rewrite the following text:")
    
    # 🔁 Simulate tone adaptation (in real app, replace this with Watsonx LLM call)
    rewritten_text = f"{prompt}\n\n{text}"

    return rewritten_text
