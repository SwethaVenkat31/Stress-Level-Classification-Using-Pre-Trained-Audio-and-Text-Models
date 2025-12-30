# Stress Level Classification Using Pre-Trained Audio and Text Models

This project is a simple web application that estimates whether a user's communication appears **stressed** or **calm** based on text input and speech audio. It uses a pre-trained speech emotion recognition model for audio and a lightweight rule-based model for text, wrapped in an easy-to-use Streamlit interface. [file:10][file:11]

> ⚠️ Disclaimer: This tool is for awareness and educational purposes only, not for medical or clinical diagnosis. [file:10][file:11]

---

## Features

- 📝 **Text-based stress detection**  
  - User types any sentence/paragraph.  
  - A rule-based model checks for stress-related keywords and outputs a label (e.g., Neutral / Calm, Mild Stress, Stressed) with a simple score.  

- 🎤 **Audio-based stress detection**  
  - User uploads a `.wav` audio file.  
  - A pre-trained Hugging Face model (`superb/wav2vec2-base-superb-er`) predicts emotion (angry, happy, neutral, sad), which is mapped to a stress label (Stressed vs Neutral / Calm). [file:10]  

- 🌐 **Interactive web UI with Streamlit**  
  - Single-page app with separate sections for text and audio.  
  - Displays predicted label, detected emotion (for audio), and confidence score. [file:11]

---

## Tech Stack

- **Frontend / App:** Streamlit [file:11]  
- **Language:** Python  
- **Audio Model:** Hugging Face Transformers + PyTorch (`AutoModelForAudioClassification`, `AutoFeatureExtractor`) [file:10]  
- **Audio Processing:** `soundfile`, `librosa`, `numpy` [file:10]  
- **Text Model:** Custom rule-based classifier (`text_model.py`)  

---

## Project Structure
├── app.py # Streamlit app (UI + routing)​
├── audio_model.py # Uses pre-trained audio model to classify stress from audio​
├── text_model.py # Simple rule-based text stress classifier
├── audio_utils.py # MFCC feature extractor (optional / for future work)​
├── requirements.txt # Python dependencies​
└── README.md


---

## How to Run the Project

### 1. Clone the repository

### 2. Create and activate virtual environment (optional but recommended)
python -m venv venv

Windows
venv\Scripts\activate

Linux / macOS
source venv/bin/activate


### 3. Install dependencies
pip install -r requirements.txt


`requirements.txt` includes: `streamlit`, `transformers`, `torch`, `soundfile`, `numpy`, `librosa`, `scikit-learn`, `pydub`. [file:13]

### 4. Run the Streamlit app


Open the local URL shown in the terminal (usually `http://localhost:8501`). [file:11]

---

## How to Use

### Text-based stress detection

1. Go to the **"Text-Based Stress Detection"** section. [file:11]  
2. Type your text (e.g., “I am very anxious about my exams and deadlines”).  
3. Click **Analyze Text**.  
4. The app will show:
   - A text label like *Neutral / Calm*, *Mild Stress*, or *Stressed*.  
   - A numeric stress score between 0 and 1.  

### Audio-based stress detection

1. Go to the **"Audio-Based Stress Detection"** section. [file:11]  
2. Upload a `.wav` file (2–10 seconds of clear speech).  
3. Click **Analyze Audio**.  
4. The app will show:
   - Overall stress label (*Stressed* or *Neutral / Calm*).  
   - Detected emotion (*angry*, *happy*, *neutral*, or *sad*).  
   - Confidence score. [file:10][file:11]  

---

## Target Users and Use Cases

- **Students & working professionals**  
  - Quick awareness of how their emails or voice notes might sound in terms of stress. [file:11]  

- **Counseling cells / colleges**  
  - Demonstration tool in labs or awareness programs related to stress and mental health. [file:11]  

- **Developers & researchers**  
  - Starter template to explore multimodal (text + audio) emotion/stress detection using pre-trained models. [file:10][file:11]  

> This app is intended for self-reflection and educational demonstrations, not for diagnosis or treatment. [file:10][file:11]

---

## Limitations

- Audio model is trained for **emotion recognition**, not directly for clinical stress detection. Stress is approximated: `angry` and `sad` are mapped to *Stressed*, others to *Neutral / Calm*. [file:10]  
- Text model is a simple keyword-based approach, not a full NLP model.  
- Performance may vary with language, accent, audio quality, and background noise. [file:10]  

---

## Future Work

- Replace rule-based text model with a transformer-based sentiment/emotion classifier.  
- Use or fine-tune models specifically trained on stress/mental-health datasets rather than generic emotion labels. [file:10]  
- Develop a **multimodal fusion** model that combines both text and audio inputs for a single stress score. [file:10][file:11]  
- Add user accounts and dashboards to visualize stress trends over time (while respecting privacy). [file:11]  
- Deploy on cloud platforms (e.g., Streamlit Community Cloud, Hugging Face Spaces) for easy access.  

---

## Acknowledgements

- Pre-trained audio emotion model: `superb/wav2vec2-base-superb-er` from Hugging Face Transformers. [file:10]  
- Streamlit for fast web app development. [file:11]

---

## About the Author

Hi, I am Swetha, a Data Science student with a strong interest in Artificial Intelligence, Machine Learning, and real-world applications for mental health and productivity.

This project was built as part of my academic and self-learning journey to explore multimodal AI (text + audio) and to understand how emotion and stress can be detected using pre-trained models and simple web interfaces.







