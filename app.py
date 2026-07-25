import streamlit as st
from deep_translator import GoogleTranslator

# Page configuration
st.set_page_config(page_title="Language Translation Tool", page_icon="🌐", layout="centered")

st.title("🌐 Language Translation Tool")
st.write("Translate text seamlessly across multiple languages!")

# Available languages dictionary
LANGUAGES = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Hindi": "hi",
    "Telugu": "te",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Arabic": "ar",
    "Italian": "it",
    "Russian": "ru"
}

# Source text input
text_input = st.text_area("Enter text to translate:", placeholder="Type something here...", height=150)

# Language selection
col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("Source Language", list(LANGUAGES.keys()), index=0)
with col2:
    target_lang = st.selectbox("Target Language", list(LANGUAGES.keys()), index=1)

# Translation logic
if st.button("Translate Text", type="primary"):
    if text_input.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        try:
            src_code = LANGUAGES[source_lang]
            target_code = LANGUAGES[target_lang]
            
            # Translate using deep-translator
            translated_text = GoogleTranslator(source=src_code, target=target_code).translate(text_input)
            
            st.success("Translation Completed!")
            st.text_area("Translated Text:", value=translated_text, height=150)
            
        except Exception as e:
            st.error(f"An error occurred during translation: {e}")