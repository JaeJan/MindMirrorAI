import streamlit as st
import pandas as pd
from textblob import TextBlob
from datetime import datetime
import matplotlib.pyplot as plt

# 🌙 Page Config
st.set_page_config(
    page_title="MindMirror AI",
    page_icon="🩸",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 🖤 Dark Vampire CSS
st.markdown("""
    <style>
    body {
        background-color: #1A1A1A;
        color: #E6E6E6;
        font-family: 'Courier New', monospace;
    }
    .stApp {
        background-color: #1A1A1A;
    }
    h1 {
        color: #FF0000;
        text-align: center;
        font-family: 'Garamond', serif;
    }
    h2, h3 {
        color: #FF4444;
    }
    textarea {
        background-color: #2E2E2E !important;
        color: #E6E6E6 !important;
        border-radius: 12px !important;
        border: 2px solid #FF0000 !important;
    }
    div.stButton > button {
        background-color: #8B0000;
        color: #FFFFFF;
        border-radius: 10px;
        height: 3em;
        width: 8em;
        border: none;
        font-size: 16px;
    }
    div.stButton > button:hover {
        background-color: #FF0000;
        color: #FFFFFF;
    }
    </style>
""", unsafe_allow_html=True)

# 🩸 Title
st.title("🩸 MindMirror AI")
st.subheader("A dark reflection of your thoughts and emotions 🖤")

# ✍️ Journal input
text = st.text_area("Write your thought or reflection for today:")

# 🌑 Function to interpret mood
def interpret_sentiment(score):
    if score > 0.3:
        return "Strongly Positive 🌕"
    elif score > 0:
        return "Mildly Positive 🌗"
    elif score == 0:
        return "Neutral 🌘"
    elif score > -0.3:
        return "Mildly Negative 🌑"
    else:
        return "Strongly Negative 🦇"

# 🩸 Analyze button
if st.button("🩸 Analyze"):
    score = TextBlob(text).sentiment.polarity
    meaning = interpret_sentiment(score)

    st.markdown("### 🧩 AI Reflection")
    st.write(f"**Sentiment Score:** {score:.2f}")
    st.write(f"**Interpretation:** {meaning}")

    # Save the text
    new_row = pd.DataFrame({
        "Date": [datetime.now().strftime("%d-%m-%Y")],
        "Text": [text],
        "Sentiment": [score],
        "Interpretation": [meaning]
    })

    try:
        old = pd.read_csv("Journal - Sheet1.csv")
        df = pd.concat([old, new_row], ignore_index=True)
    except:
        df = new_row

    df.to_csv("Journal - Sheet1.csv", index=False)
    st.success("🖤 Saved your reflection successfully!")

# 🩸 Mood Graph button
if st.button("🩸 Show Mood Graph"):
    df = pd.read_csv("Journal - Sheet1.csv")
    plt.figure(figsize=(8,4))
    plt.scatter(df["Date"], df["Sentiment"], c="#FF0000", s=100, edgecolors="white")
    plt.xticks(rotation=45)
    plt.title("🩸 Mood Pattern Over Time", fontsize=14)
    plt.xlabel("Date")
    plt.ylabel("Sentiment")
    plt.grid(True, linestyle="--", alpha=0.5, color="#555555")
    st.pyplot(plt)

