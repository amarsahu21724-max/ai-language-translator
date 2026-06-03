import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile
import os

# ===============/  PAGE CONFIG  \====================

st.set_page_config(
    page_title="AI Translator",
    page_icon="🔤",
    layout="wide"
)


# ==================/  TITLE  \======================

st.title("🔤 AI Language Translator")
st.caption("Translate text instantly with Copy and Listen Feature")


# ==================/  LANGUAGES \======================

languages = {
    "English": "en",
    "Hindi": "hi",
    "Sanskrit": "sa",
    "Gujarati": "gu",
    "Punjabi": "pa",
    "Afrikaans": "af",
    "Albanian": "sq",
    "Amharic": "am",
    "Arabic": "ar",
    "Armenian": "hy",
    "Assamese": "as",
    "Aymara": "ay",
    "Azerbaijani": "az",
    "Bambara": "bm",
    "Basque": "eu",
    "Belarusian": "be",
    "Bengali": "bn",
    "Bhojpuri": "bho",
    "Bosnian": "bs",
    "Bulgarian": "bg",
    "Burmese": "my",
    "Catalan": "ca",
    "Cebuano": "ceb",
    "Chichewa": "ny",
    "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW",
    "Corsican": "co",
    "Croatian": "hr",
    "Czech": "cs",
    "Danish": "da",
    "Dhivehi": "dv",
    "Dogri": "doi",
    "Dutch": "nl",    "Esperanto": "eo",
    "Estonian": "et",
    "Ewe": "ee",
    "Filipino": "fil",
    "Finnish": "fi",
    "French": "fr",
    "Frisian": "fy",
    "Galician": "gl",
    "Georgian": "ka",
    "German": "de",
    "Greek": "el",
    "Guarani": "gn",
    "Haitian Creole": "ht",
    "Hausa": "ha",
    "Hawaiian": "haw",
    "Hebrew": "he",  "Hmong": "hmn",
    "Hungarian": "hu",
    "Icelandic": "is",
    "Igbo": "ig",
    "Ilocano": "ilo",
    "Indonesian": "id",
    "Irish": "ga",
    "Italian": "it",
    "Japanese": "ja",
    "Javanese": "jw",
    "Kannada": "kn",
    "Kazakh": "kk",
    "Khmer": "km",
    "Kinyarwanda": "rw",
    "Konkani": "gom",
    "Korean": "ko",
    "Krio": "kri",
    "Kurdish (Kurmanji)": "ku",
    "Kurdish (Sorani)": "ckb",
    "Kyrgyz": "ky",
    "Lao": "lo",
    "Latin": "la",
    "Latvian": "lv",
    "Lingala": "ln",
    "Lithuanian": "lt",
    "Luganda": "lg",
    "Luxembourgish": "lb",
    "Macedonian": "mk",
    "Maithili": "mai",
    "Malagasy": "mg",
    "Malay": "ms",
    "Malayalam": "ml",
    "Maltese": "mt",
    "Maori": "mi",
    "Marathi": "mr",
    "Meiteilon (Manipuri)": "mni-Mtei",
    "Mizo": "lus",
    "Mongolian": "mn",
    "Nepali": "ne",
    "Norwegian": "no",
    "Odia (Oriya)": "or",
    "Oromo": "om",
    "Pashto": "ps",
    "Persian": "fa",
    "Polish": "pl",
    "Portuguese": "pt",    
    "Quechua": "qu",
    "Romanian": "ro",
    "Russian": "ru",
    "Samoan": "sm",
    "Scots Gaelic": "gd",
    "Sepedi": "nso",
    "Serbian": "sr",
    "Sesotho": "st",
    "Shona": "sn",
    "Sindhi": "sd",
    "Sinhala": "si",
    "Slovak": "sk",
    "Slovenian": "sl",
    "Somali": "so",
    "Spanish": "es",
    "Sundanese": "su",
    "Swahili": "sw",
    "Swedish": "sv",
    "Tajik": "tg",
    "Tamil": "ta",
    "Tatar": "tt",
    "Telugu": "te",
    "Thai": "th",
    "Tigrinya": "ti",
    "Tsonga": "ts",
    "Turkish": "tr",
    "Turkmen": "tk",
    "Twi": "ak",
    "Ukrainian": "uk",
    "Urdu": "ur",
    "Uyghur": "ug",
    "Uzbek": "uz",
    "Vietnamese": "vi",
    "Welsh": "cy",
    "Xhosa": "xh",
    "Yiddish": "yi",
    "Yoruba": "yo",
    "Zulu": "zu"
}


# =================/  SESSION STATE \======================

if "translation_output" not in st.session_state:
    st.session_state.translation_output = ""


# =================/  LANGUAGE BAR  \======================

lang1, swap_col, lang2 = st.columns([4, 1, 4])

with lang1:
    source_options = ["Auto Detect"] + list(languages.keys())

    source_lang = st.selectbox(
        "Source Language",
        source_options,
        index=0
    )

with swap_col:
    st.write("")
    st.write("")
    st.button("⇄", disabled=True)

with lang2:
    target_lang = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=1
    )

st.divider()


# =================/  TRANSLATOR PANELS  \======================

left_col, right_col = st.columns(2)

with left_col:
    st.subheader("📝 Original Text")

    input_text = st.text_area(
        "",
        height=150,
        placeholder="Type here...",
        label_visibility="collapsed"
    )

with right_col:
    st.subheader("🔤 Translation")

    st.text_area(
        "",
        value=st.session_state.translation_output,
        height=150,
        disabled=True,
        label_visibility="collapsed"
    )

st.divider()


# =================/  ACTION BUTTONS \======================

btn1, btn2, btn3 = st.columns(3)

with btn1:
    translate_clicked = st.button(
        "Translate",
        type="primary",
        use_container_width=True
    )

with btn2:
    copy_clicked = st.button(
        "📋 Copy",
        use_container_width=True
    )

with btn3:
    listen_clicked = st.button(
        "🔊 Listen",
        use_container_width=True
    )


# ==================/  TRANSLATION LOGIC \======================

if translate_clicked:

    if not input_text.strip():
        st.warning("⚠️ Please enter some text first.")

    elif (
        source_lang != "Auto Detect"
        and source_lang == target_lang
    ):
        st.warning(
            "⚠️ Source and Target languages must be different."
        )

    else:
        try:

            src_code = (
                "auto"
                if source_lang == "Auto Detect"
                else languages[source_lang]
            )

            translated = GoogleTranslator(
                source=src_code,
                target=languages[target_lang]
            ).translate(input_text)

            st.session_state.translation_output = translated

            st.rerun()

        except Exception as e:
            st.error(f"Translation Error: {e}")


# ==================/  COPY BUTTON  \======================

if copy_clicked:

    if st.session_state.translation_output:
        st.code(
            st.session_state.translation_output,
            language=None
        )
        st.success(
            "Use the copy icon in the top-right corner."
        )
    else:
        st.warning("No translation available.")


# ==================/  AUDIO BUTTON  \======================

if listen_clicked:

    if st.session_state.translation_output:

        try:
            tts = gTTS(
                text=st.session_state.translation_output,
                lang=languages[target_lang]
            )

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".mp3"
            ) as fp:

                temp_file = fp.name
                tts.save(temp_file)

            with open(temp_file, "rb") as audio:
                st.audio(
                    audio.read(),
                    format="audio/mp3"
                )

            os.unlink(temp_file)

        except Exception as e:
            st.error(
                f"Audio Generation Error: {e}"
            )

    else:
        st.warning(
            "Translate something first."
        )