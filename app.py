
import os
import requests
import streamlit as st
import pandas as pd

# ---------------- CONFIG ----------------

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(
    page_title="SpamGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b1120;
    color: #f1f5f9;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1250px;
}

[data-testid="stSidebar"] {
    background: #111a2e;
    border-right: 1px solid #26334b;
}

.hero {
    background: linear-gradient(120deg, #172554, #312e81, #581c87);
    padding: 35px;
    border-radius: 18px;
    border: 1px solid #5145a5;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #c7d2fe;
    font-size: 15px;
}

.section-title {
    color: #f8fafc;
    font-size: 21px;
    font-weight: 700;
    margin: 20px 0 12px;
}

.info-card {
    background: #151f33;
    border: 1px solid #293750;
    padding: 20px;
    border-radius: 14px;
    margin-bottom: 15px;
}

.result-spam {
    background: #3b1420;
    border: 1px solid #ef4444;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}

.result-ham {
    background: #102e2a;
    border: 1px solid #10b981;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}

.result-spam h2 {
    color: #fca5a5;
}

.result-ham h2 {
    color: #6ee7b7;
}

.small-muted {
    color: #94a3b8;
    font-size: 13px;
}

.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #4f46e5);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    padding: 10px;
    width: 100%;
}

.stButton > button:hover {
    border: 1px solid #a78bfa;
    color: white;
}

textarea {
    background: #111c30 !important;
    color: white !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
}

div[data-baseweb="input"] input {
    background: #111c30;
    color: white;
}

div[data-testid="stMetric"] {
    background: #151f33;
    padding: 16px;
    border: 1px solid #293750;
    border-radius: 12px;
}

hr {
    border-color: #293750;
}
</style>
""", unsafe_allow_html=True)


# ---------------- API FUNCTIONS ----------------

def check_api():
    try:
        response = requests.get(f"{API_URL}/health", timeout=3)
        return response.status_code == 200
    except requests.RequestException:
        return False


def predict_message(message):
    response = requests.post(
        f"{API_URL}/predict",
        json={"text": message},
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def predict_batch(messages):
    response = requests.post(
        f"{API_URL}/predict/batch",
        json={"texts": messages},
        timeout=30
    )
    response.raise_for_status()
    return response.json()["predictions"]


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 🛡️ SpamGuard AI")

    st.caption("INTELLIGENT MESSAGE SECURITY")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Choose page",
        ["Dashboard", "Batch Detection", "History", "About"],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Backend Status")

    if check_api():
        st.success("● API Connected")
    else:
        st.error("● API Disconnected")

    st.caption(f"Backend: {API_URL}")

    st.divider()

    st.caption("Powered by Python, FastAPI, Streamlit & Scikit-learn")


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🛡️ SpamGuard AI</h1>
    <p>Intelligent SMS classification powered by Machine Learning.</p>
    <p>Detect suspicious messages and protect your digital communication.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">Message Analysis</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="small-muted">Enter an SMS message below to identify whether it is spam or legitimate.</p>',
        unsafe_allow_html=True
    )

    message = st.text_area(
        "Message",
        placeholder="Example: Congratulations! You have won a free prize. Claim your reward now...",
        height=180,
        max_chars=10000,
        label_visibility="collapsed"
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        analyze = st.button("🔍  Analyze Message", use_container_width=True)

    with col2:
        clear = st.button("🗑️  Clear Message", use_container_width=True)

    if clear:
        st.rerun()

    if analyze:

        if not message.strip():
            st.warning("Please enter a message first.")

        else:
            try:
                with st.spinner("AI is analyzing your message..."):

                    result = predict_message(message.strip())

                label = result["label"].upper()
                confidence = result["confidence"] * 100

                st.session_state.history.insert(0, {
                    "Message": message.strip(),
                    "Prediction": label,
                    "Confidence": confidence
                })

                st.markdown(
                    '<div class="section-title">Analysis Result</div>',
                    unsafe_allow_html=True
                )

                if result["is_spam"]:

                    st.markdown(f"""
                    <div class="result-spam">
                        <h2>🚨 SPAM DETECTED</h2>
                        <p>This message has been classified as suspicious.</p>
                        <h1>{confidence:.2f}%</h1>
                        <p>Prediction confidence</p>
                    </div>
                    """, unsafe_allow_html=True)

                    st.warning("Avoid clicking unknown links or sharing personal information.")

                else:

                    st.markdown(f"""
                    <div class="result-ham">
                        <h2>✅ LEGITIMATE MESSAGE</h2>
                        <p>This message has been classified as normal (HAM).</p>
                        <h1>{confidence:.2f}%</h1>
                        <p>Prediction confidence</p>
                    </div>
                    """, unsafe_allow_html=True)

                st.progress(result["confidence"])

            except requests.RequestException as error:
                st.error(f"Backend connection failed: {error}")

            except (KeyError, ValueError) as error:
                st.error(f"Unexpected API response: {error}")


# ---------------- BATCH DETECTION ----------------

elif page == "Batch Detection":

    st.markdown("## 📋 Batch Message Detection")

    st.caption("Analyze multiple SMS messages in one request.")

    messages_input = st.text_area(
        "Enter messages (one message per line)",
        height=200,
        placeholder="Congratulations! You won a prize!\nHey, are we meeting today?\nClaim your free reward now!"
    )

    if st.button("🚀 Analyze All Messages"):

        messages = [
            item.strip()
            for item in messages_input.splitlines()
            if item.strip()
        ]

        if not messages:
            st.warning("Enter at least one message.")

        elif len(messages) > 32:
            st.warning("Maximum 32 messages per batch.")

        else:
            try:
                with st.spinner("Analyzing messages..."):

                    predictions = predict_batch(messages)

                rows = []

                for msg, prediction in zip(messages, predictions):

                    rows.append({
                        "Message": msg,
                        "Prediction": prediction["label"].upper(),
                        "Confidence": f'{prediction["confidence"] * 100:.2f}%'
                    })

                    st.session_state.history.insert(0, {
                        "Message": msg,
                        "Prediction": prediction["label"].upper(),
                        "Confidence": prediction["confidence"] * 100
                    })

                st.success(f"Successfully analyzed {len(rows)} messages!")

                df = pd.DataFrame(rows)

                spam_count = sum(
                    1 for item in predictions if item["is_spam"]
                )

                col1, col2, col3 = st.columns(3)

                col1.metric("Total Messages", len(rows))
                col2.metric("Spam Detected", spam_count)
                col3.metric("Normal Messages", len(rows) - spam_count)

                st.dataframe(df, use_container_width=True, hide_index=True)

                st.download_button(
                    "⬇️ Download Results CSV",
                    data=df.to_csv(index=False).encode("utf-8"),
                    file_name="spamguard_results.csv",
                    mime="text/csv"
                )

            except requests.RequestException as error:
                st.error(f"Batch prediction failed: {error}")


# ---------------- HISTORY ----------------

elif page == "History":

    st.markdown("## 🕘 Prediction History")

    if not st.session_state.history:

        st.info("No messages analyzed yet. Start from the Dashboard.")

    else:

        total = len(st.session_state.history)

        spam = sum(
            1 for item in st.session_state.history
            if item["Prediction"] == "SPAM"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Analyzed", total)
        col2.metric("Spam", spam)
        col3.metric("Ham", total - spam)

        st.dataframe(
            pd.DataFrame(st.session_state.history),
            use_container_width=True,
            hide_index=True
        )

        if st.button("Clear History"):
            st.session_state.history = []
            st.rerun()


# ---------------- ABOUT ----------------

elif page == "About":

    st.markdown("## About SpamGuard AI")

    st.markdown("""
    SpamGuard AI is an SMS classification application built using
    Natural Language Processing and Machine Learning.

    ### Technology Stack

    - **Python:** Core programming language
    - **TF-IDF:** Text feature extraction
    - **Naive Bayes:** Classification algorithm
    - **Scikit-learn:** Machine learning framework
    - **FastAPI:** Backend REST API
    - **Streamlit:** Interactive frontend

    ### How it works

    1. User enters an SMS message.
    2. The frontend sends the message to FastAPI.
    3. The trained TF-IDF classifier processes the text.
    4. The API returns a spam or ham prediction.
    5. The frontend displays the prediction and confidence.
    """)


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center><p class='small-muted'>🛡️ SpamGuard AI | Built with Python, "
    "Streamlit, FastAPI & Machine Learning</p></center>",
    unsafe_allow_html=True
)
