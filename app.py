import streamlit as st
from deep_translator import GoogleTranslator

# Page settings
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }

    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #4B8BBE;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: gray;
        margin-bottom: 30px;
    }

    .result-box {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="title">🌍 AI Language Translator</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Translate text instantly into multiple languages</p>', unsafe_allow_html=True)

# Languages
languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Korean": "ko"
}

# Input text
text = st.text_area("✍ Enter Text", height=150)

# Language selection
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox("From", languages.keys())

with col2:
    target_lang = st.selectbox("To", languages.keys())

# Translate button
if st.button("🚀 Translate"):

    if text.strip() == "":
        st.warning("Please enter some text")
    else:
        translated = GoogleTranslator(
            source=languages[source_lang],
            target=languages[target_lang]
        ).translate(text)

        st.markdown(f"""
        <div class="result-box">
            <h3>✅ Translated Text</h3>
            <p style="font-size:20px;">{translated}</p>
        </div>
        """, unsafe_allow_html=True)

        st.code(translated, language=None)

# Footer
st.markdown("---")
