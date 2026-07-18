!pip -q install google-genai gradio SpeechRecognition gTTS pydub

import os
import tempfile
import gradio as gr
import speech_recognition as sr
from gtts import gTTS
from google import genai

API_KEY = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=API_KEY)

def speech_to_text(audio):
    recognizer = sr.Recognizer()

    with sr.AudioFile(audio) as source:
        audio_data = recognizer.record(source)

    try:
        return recognizer.recognize_google(audio_data)
    except Exception:
        return "Sorry, I couldn't understand."

def ask_gemini(text):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=text
    )
    return response.text

def text_to_speech(text):
    tts = gTTS(text)
    path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3").name
    tts.save(path)
    return path

def voice_assistant(audio):
    user_text = speech_to_text(audio)
    ai_reply = ask_gemini(user_text)
    voice = text_to_speech(ai_reply)

    return user_text, ai_reply, voice

demo = gr.Interface(
    fn=voice_assistant,
    inputs=gr.Audio(type="filepath", label="Speak"),
    outputs=[
        gr.Textbox(label="You Said"),
        gr.Textbox(label="Gemini Response"),
        gr.Audio(label="Voice Response")
    ],
    title="Simple AI Voice Assistant"
)

demo.launch(debug=True, share=True)
