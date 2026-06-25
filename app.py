import gradio as gr
import pyttsx3
import uuid
import shutil
audio_store = None
server_file = None
def text_to_speech(text):
    engine = pyttsx3.init()
    filename = f"output_{uuid.uuid4().hex}.wav"
    engine.save_to_file(text, filename)
    engine.runAndWait()
    engine.stop()
    return filename
def upload_audio(file):
    global audio_store, server_file
    if file is None:
        return None, "No file selected"
    audio_store = file
    server_file = "server_audio.wav"
    shutil.copy(file, server_file)
    name = file.split("\\")[-1]
    return file, f"File uploaded successfully: {name}"
def generate_tts(text):
    if not text:
        return None
    return text_to_speech(text)
def get_from_server():
    global server_file
    if server_file is None:
        return None
    return server_file
with gr.Blocks() as app:
    gr.Markdown("# 🎧 Audio + Offline TTS System")
    gr.Markdown("## 📁 Upload Audio")
    audio_input = gr.Audio(
        sources=["upload"],
        type="filepath"
    )
    uploaded_audio = gr.Audio(label="Uploaded Audio")
    status = gr.Textbox(label="Status")
    gr.Button("Upload Audio").click(
        upload_audio,
        inputs=audio_input,
        outputs=[uploaded_audio, status]
    )
    gr.Markdown("## 🎤 Text To Speech")
    text_input = gr.Textbox(label="Enter Text")
    tts_audio = gr.Audio(label="Generated Speech")
    gr.Button("Generate Speech").click(
        generate_tts,
        inputs=text_input,
        outputs=tts_audio
    )
    gr.Markdown("## 🌐 Server Audio")
    server_audio = gr.Audio(label="Received From Server")

    gr.Button("Get From Server").click(
        get_from_server,
        outputs=server_audio
    )
app.launch()