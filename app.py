import streamlit as st
from deep_translator import GoogleTranslator

# Page Configuration
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

# Title
st.title("🌍 Language Translation Tool")
st.write("Translate text between different languages.")

# Language Dictionary
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja"
}

# Dropdowns
source_lang = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

target_lang = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

# Input Text
text = st.text_area(
    "Enter Text",
    height=150
)

# Translate Button
if st.button("Translate"):
    
    if text.strip() == "":
        st.warning("Please enter some text.")
    
    else:
        try:
            translated = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text)

            st.success("Translation Completed!")

            st.text_area(
                "Translated Text",
                translated,
                height=150
            )

        except Exception as e:
            st.error(f"Error: {e}")