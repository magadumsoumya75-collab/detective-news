# pyrefly: ignore [missing-import]
import streamlit as st

st.title("🕵️ Detective News Chatbot")

news = {
    "AI": "AI is transforming technology and research.",
    "Cyber Crime": "Cybersecurity remains a major concern worldwide.",
    "Science": "New scientific discoveries are being reported globally.",
    "Technology": "Technology companies continue to develop new innovations."
}

query = st.text_input("🔎 Enter a news topic:")

if query:
    found = False
    for topic, story in news.items():
        if query.lower() in topic.lower():
            st.success(f"📰 {topic}")
            st.write(story)
            found = True

    if not found:
        st.warning("No matching news found.")