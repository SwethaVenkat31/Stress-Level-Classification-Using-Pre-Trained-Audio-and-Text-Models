# audio_model.py
from transformers import AutoModelForAudioClassification, AutoFeatureExtractor
import torch
import soundfile as sf
import librosa

model_name = "superb/wav2vec2-base-superb-er"

extractor = AutoFeatureExtractor.from_pretrained(model_name)
model = AutoModelForAudioClassification.from_pretrained(model_name)

id2label = {0: "angry", 1: "happy", 2: "neutral", 3: "sad"}

def predict_audio_stress(file_path):
    audio, sr = sf.read(file_path)

    # If stereo, convert to mono
    if len(audio.shape) > 1:
        audio = audio.mean(axis=1)

    # Trim long audio (>10 sec)
    max_len = 16000 * 10
    if len(audio) > max_len:
        audio = audio[:max_len]

    # Resample to 16k if needed
    if sr != 16000:
        audio = librosa.resample(audio, orig_sr=sr, target_sr=16000)
        sr = 16000

    inputs = extractor(audio, sampling_rate=sr, return_tensors="pt")

    with torch.no_grad():
        logits = model(**inputs).logits

    scores = torch.softmax(logits, dim=1).numpy()[0]
    emotion_id = scores.argmax()
    emotion = id2label[emotion_id]
    confidence = float(scores.max())

    if emotion in ["angry", "sad"]:
        return "Stressed", emotion, confidence
    else:
        return "Neutral / Calm", emotion, confidence
