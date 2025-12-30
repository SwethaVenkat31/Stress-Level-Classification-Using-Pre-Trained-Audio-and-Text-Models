# text_model.py
from typing import Tuple

NEGATIVE_WORDS = [
    "stressed", "stress", "anxious", "anxiety", "tired", "sad", "angry",
    "worried", "depressed", "pressure", "overwhelmed", "frustrated", "nervous"
]

def predict_text_stress(text: str) -> Tuple[str, float]:
    text_lower = text.lower()
    hits = sum(1 for w in NEGATIVE_WORDS if w in text_lower)

    if hits == 0:
        label = "Neutral / Calm"
        score = 0.1
    elif hits == 1:
        label = "Mild Stress"
        score = 0.5
    else:
        label = "Stressed"
        score = min(1.0, 0.5 + 0.1 * hits)

    return label, score
