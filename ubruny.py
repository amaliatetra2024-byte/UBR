import streamlit as st

# -------------------------
# Konfigurasi
# -------------------------
JAWABAN_BENAR = 100
st.set_page_config(page_title="UNY BATTLE ROYALE", layout="centered")

# -------------------------
# Tema Global (Aman untuk Streamlit)
# -------------------------
st.markdown("""
    <style>
        body {
            background-color: #fadab6;
        }
        .title-text {
            font-size: 70px;
            font-weight: 900;
            text-align: center;
            color: #5C3A00; /* coklat gelap */
            margin-bottom: 0px;
        }
        .subtitle-text {
            font-size: 45px;   /* ukuran teks ROUND */
            text-align: center;
            color: #8c6b3a;
            margin-bottom: 35px;
        }
        .box {
            background: #fffdf7;
            padding: 20px;
            border-radius: 15px;
            border: 3px solid #D4AF37; /* gold */
            box-shadow: 0 7px 16px rgba(0,0,0,0.15);
        }
        .result {
            font-size: 45px;
            font-weight: 800;
            text-align: center;
            margin-top: 10px;
        }
    </style>
""", unsafe_allow_html=True)

# ======================
# Audio Sources (bisa diganti)
# ======================
sound_benar = "https://www.myinstants.com/media/sounds/correct-answer-new.mp3"
sound_salah = "https://www.myinstants.com/media/sounds/wrong-answer-sound-effect.mp3"

def play_audio(url):
    audio_html = f"""
        <audio autoplay>
            <source src="{url}" type="audio/mpeg">
        </audio>
    """
    st.markdown(audio_html, unsafe_allow_html=True)

# -------------------------
# Layout
# -------------------------
st.markdown("<div class='title-text'>UNY BATTLE ROYALE</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle-text'>ROUND 1</div>", unsafe_allow_html=True)

with st.container():
    st.markdown("<div class='box'>", unsafe_allow_html=True)

    with st.form("form_jawaban"):
        jawaban_raw = st.text_input("Masukkan jawaban (angka):", type="password")
        submit = st.form_submit_button("Kirim")

    if submit:
        try:
            jawaban = int(jawaban_raw)
            if jawaban == JAWABAN_BENAR:
                st.markdown("<div class='result' style='color:green;'>✔ BENAR!</div>", unsafe_allow_html=True)
                play_audio(sound_benar)
            else:
                st.markdown("<div class='result' style='color:#b30000;'>✘ SALAH</div>", unsafe_allow_html=True)
                play_audio(sound_salah)
        except:
            st.markdown("<div class='result' style='color:#b30000;'>Masukkan angka valid!</div>", unsafe_allow_html=True)
            play_audio(sound_salah)

    st.markdown("</div>", unsafe_allow_html=True)
