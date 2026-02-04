import streamlit as st
import pickle
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
import numpy as np

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Smishing Detection | Cyber Defense",
    page_icon="🛡️",
    layout="centered"
)

# ================= CYBER DARK THEME =================
st.markdown("""
<style>
.stApp {
    background-color: #05060f;
    color: #ffffff;
}

/* Title */
.cyber-title {
    text-align: center;
    font-size: 44px;
    font-weight: 900;
    color: #00eaff;
    text-shadow: 0 0 18px rgba(0,234,255,0.9);
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #facc15;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 35px;
}

/* Card */
.card {
    background: #0a0f1f;
    border: 2px solid #00eaff;
    border-radius: 18px;
    padding: 26px;
    box-shadow: 0 0 30px rgba(0,234,255,0.35);
    margin-bottom: 30px;
}

/* Info Cards */
.info-card {
    background: #0a0f1f;
    border: 2px solid #facc15;
    color: #facc15;
    font-weight: 800;
    border-radius: 18px;
    padding: 24px;
    text-align: center;
    box-shadow: 0 0 30px rgba(250,204,21,0.7);
    font-size: 17px;
}

/* LABEL TEXT – SOFT WHITE */
label {
    color: #e5e7eb !important;
    font-size: 18px !important;
    font-weight: 700 !important;
}

/* Text Area */
textarea {
    background-color: #020617 !important;
    color: #ffffff !important;
    border-radius: 16px !important;
    border: 2px solid #facc15 !important;
    font-size: 17px !important;
    font-weight: 600 !important;
}

/* Placeholder text */
textarea::placeholder {
    color: #cbd5e1 !important;
    opacity: 1 !important;
}

/* Analyze Button */
div.stButton > button {
    background: linear-gradient(90deg, #ff004c, #ff0000);
    color: #ffffff;
    height: 3.2em;
    border-radius: 16px;
    font-size: 20px;
    font-weight: 900;
    box-shadow: 0 0 30px rgba(255,0,76,0.9);
}

/* Smishing Alert */
.alert-danger {
    background: #2a0404;
    border: 3px solid #ff0000;
    color: #ffffff;
    padding: 32px;
    border-radius: 20px;
    font-size: 24px;
    font-weight: 900;
    text-align: center;
    box-shadow: 0 0 40px rgba(255,0,0,1);
}

/* Legit Alert */
.alert-safe {
    background: #012e1f;
    border: 3px solid #00ff88;
    color: #ffffff;
    padding: 32px;
    border-radius: 20px;
    font-size: 24px;
    font-weight: 900;
    text-align: center;
    box-shadow: 0 0 40px rgba(0,255,136,1);
}

/* Footer */
.footer {
    text-align: center;
    color: #e5e7eb;
    font-size: 15px;
    font-weight: 700;
    margin-top: 50px;
}

/* Custom Progress Bar */
.progress-container {
    background-color: #111827;
    border-radius: 12px;
    height: 30px;
    width: 100%;
    margin-bottom: 15px;
}
.progress-bar {
    height: 100%;
    border-radius: 12px;
    text-align: center;
    color: #fff;
    font-weight: 900;
    line-height: 30px;
}
</style>
""", unsafe_allow_html=True)

# ================= NLTK =================
nltk.download('punkt')
nltk.download('stopwords')

ps = PorterStemmer()

def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)
    y = [i for i in text if i.isalnum()]
    y = [i for i in y if i not in stopwords.words('english')]
    y = [ps.stem(i) for i in y]
    return " ".join(y)

# ================= LOAD MODEL =================
tfidf = pickle.load(open("vectorizer.pkl", "rb"))
model = pickle.load(open("model.pkl", "rb"))

# ================= HEADER =================
st.markdown("""
<div class="cyber-title">🛡️ SMISHING THREAT DETECTION SYSTEM</div>
<div class="subtitle">AI-powered SMS phishing & fraud analysis</div>
""", unsafe_allow_html=True)

# ================= INFO CARDS =================
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("<div class='info-card'>⚠️ Threat Vector<br>SMS Attacks</div>", unsafe_allow_html=True)
with col2:
    st.markdown("<div class='info-card'>🧠 NLP Engine<br>TF-IDF + ML</div>", unsafe_allow_html=True)
with col3:
    st.markdown("<div class='info-card'>📊 Output<br>Risk Score</div>", unsafe_allow_html=True)

# ================= INPUT =================
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("### 📩 Paste your message below")

input_sms = st.text_area(
    "",
    height=180,
    placeholder="Paste the SMS message here for smishing analysis..."
)
st.markdown("</div>", unsafe_allow_html=True)

# ================= PREDICTION =================
if st.button("🔍 ANALYZE THREAT", use_container_width=True):

    if input_sms.strip() == "":
        st.warning("⚠️ Please enter a message.")
    else:
        transformed_sms = transform_text(input_sms)
        vector_input = tfidf.transform([transformed_sms])

        prediction = model.predict(vector_input)[0]
        probability = model.predict_proba(vector_input)[0]

        # ✅ Risk score = probability of being SMISHING
        risk_score = probability[0] * 100

        # Determine color
        if risk_score > 70:
            bar_color = "#ff0000"  # red
        elif risk_score >= 40:
            bar_color = "#facc15"  # yellow
        else:
            bar_color = "#00ff88"  # green

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### 🧠 Threat Assessment")

        # Custom color-coded progress bar
        st.markdown(f"""
        <div class="progress-container">
            <div class="progress-bar" style="width: {risk_score}%; background-color: {bar_color};">
                {risk_score:.2f}%
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Alert
        if prediction == 0:
            st.markdown("""
            <div class="alert-danger">
            🚨 HIGH-RISK SMISHING DETECTED
            </div>
            """, unsafe_allow_html=True)
            st.markdown("#### 🔍 Why this was flagged:")
            st.write("• Suspicious keywords")
            st.write("• Urgency or reward-based language")
            st.write("• Possible malicious intent patterns")
        else:
            st.markdown("""
            <div class="alert-safe">
            ✅ MESSAGE APPEARS LEGITIMATE
            </div>
            """, unsafe_allow_html=True)
            st.markdown("#### 🔍 Why it looks safe:")
            st.write("• No phishing indicators")
            st.write("• Neutral or informational tone")
            st.write("• No harmful patterns detected")

        st.markdown("</div>", unsafe_allow_html=True)

# ================= FOOTER =================
st.markdown("""
<div class="footer">
<hr>
Cyber Defense System • Built by <b>Tharrini R</b><br>
AI for Cybersecurity | Smishing Detection Platform
</div>
""", unsafe_allow_html=True)
