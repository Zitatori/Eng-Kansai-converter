# src/dialector/web/app.py
import streamlit as st
from dialector.core.translate import en_to_ja
from dialector.core.loader import load_rules
from dialector.core.engine import apply_rules

st.set_page_config(page_title="English → Kansai", layout="centered")
st.title("English → Kansai Dialect Converter")

sample = "Thank you so much! This is very tasty!"
text = st.text_area("Input English text", sample, height=150)

# ✅ 起動時には何もしない。ボタンの中で読む。
if st.button("Convert to Kansai", type="primary"):
    try:
        ja = en_to_ja(text)
        rules = load_rules("kansai")
        kansai = apply_rules(ja, rules)
    except Exception as e:
        st.error(f"Error: {e}")
    else:
        st.subheader("Japanese (MT)")
        st.write(ja)
        st.subheader("Kansai")
        st.write(kansai)
