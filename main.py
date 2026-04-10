from TTS.api import TTS
import sounddevice as sd

# ---- Load model ----
tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=False)

# ---- Text to speak ----
text = "Hello, I am your AI assistant. I can now speak."

# ---- Generate audio ----
audio = tts.tts(text)

# ---- Play audio ----
sd.play(audio, samplerate=22050)
sd.wait()