import streamlit as st
from deep_translator import GoogleTranslator

# Set up page configuration
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌐",
    layout="centered"
)

# App Title & Description
st.title("🌐 AI Language Translation Tool")
st.markdown("A lightweight translation tool built for CodeAlpha's AI Internship program.")
st.markdown("---")

# Supported Languages Dictionary (Feel free to add more)
LANGUAGES = {
    "English": "en",
    "Urdu": "ur",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Arabic": "ar",
    "Chinese": "zh-CN",
    "Hindi": "hi"
}

# Layout: Two columns for language selection
col1, col2 = st.columns(2)

with col1:
    source_lang_name = st.selectbox("Select Source Language", list(LANGUAGES.keys()), index=0)
    source_lang_code = LANGUAGES[source_lang_name]

with col2:
    target_lang_name = st.selectbox("Select Target Language", list(LANGUAGES.keys()), index=1)
    target_lang_code = LANGUAGES[target_lang_name]

# Text Input Area
text_to_translate = st.text_area(
    f"Enter text in {source_lang_name}:", 
    placeholder="Type something here...",
    height=150
)

st.markdown("---")

# Translation Logic
if st.button("✨ Translate Text", use_container_width=True):
    if text_to_translate.strip() == "":
        st.warning("⚠️ Please enter some text to translate.")
    else:
        with st.spinner("Translating... Please wait..."):
            try:
                # Initialize the translator and send the text
                translator = GoogleTranslator(source=source_lang_code, target=target_lang_code)
                translated_text = translator.translate(text_to_translate)
                
                # Display Results
                st.success(f"🎉 Translated to {target_lang_name}:")
                st.info(translated_text)
                
                # Optional Enhancement: Copy Button feature
                st.code(translated_text, language="text")
                st.caption("💡 You can quickly copy the translated text from the box above.")
                
            except Exception as e:
                st.error(f"An error occurred during translation: {e}")