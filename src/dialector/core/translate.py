# src/dialector/core/translate.py
from functools import lru_cache
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

MODEL_NAME = "Helsinki-NLP/opus-mt-en-jap"  # ← ここが正解

@lru_cache(maxsize=1)
def load_model():
    tok = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
    return tok, model

def en_to_ja(text: str, max_new_tokens: int = 128) -> str:
    tok, model = load_model()
    inputs = tok(text, return_tensors="pt", truncation=True)
    outputs = model.generate(**inputs, max_new_tokens=max_new_tokens)
    return tok.decode(outputs[0], skip_special_tokens=True)
