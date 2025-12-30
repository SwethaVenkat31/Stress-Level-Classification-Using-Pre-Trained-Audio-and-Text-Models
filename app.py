import streamlit as st
from text_model import predict_text_stress
from audio_model import predict_audio_stress

st.title("Stress Level Classification Using Pre-Trained Audio and Text Models")
st.write("Upload text or audio to detect stress using AI.")

# TEXT SECTION
st.header("📝 Text-Based Stress Detection")
text_input = st.text_area("Enter text here:")

if st.button("Analyze Text"):
    if text_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        label, score = predict_text_stress(text_input)
        st.success(f"Prediction: {label}")
        st.write(f"Stress Score: {score:.2f}")

# AUDIO SECTION
st.header("🎤 Audio-Based Stress Detection")
audio_file = st.file_uploader("Upload audio (.wav)", type=["wav"])

if st.button("Analyze Audio"):
    if audio_file:
        # Save temp file
        with open("temp.wav", "wb") as f:
            f.write(audio_file.getbuffer())

        # Check file saved correctly
        try:
            label, emotion, confidence = predict_audio_stress("temp.wav")
            st.success(f"Prediction: {label}")
            st.write(f"Detected Emotion: {emotion}")
            st.write(f"Confidence: {confidence:.2f}")
        except Exception as e:
            st.error(f"Error processing audio: {e}")
    else:
        st.warning("Upload a WAV file.")
