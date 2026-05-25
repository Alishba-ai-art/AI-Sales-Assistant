import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# --------------------------------
# LOAD ENVIRONMENT VARIABLES
# --------------------------------
load_dotenv()

# --------------------------------
# GROQ CLIENT
# --------------------------------
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# --------------------------------
# PAGE CONFIG
# --------------------------------
st.set_page_config(
    page_title="AI Sales Assistant",
    page_icon="🤖",
    layout="centered"
)

# --------------------------------
# PAGE TITLE
# --------------------------------
st.title("🤖 AI Sales Assistant")

st.write(
    "Analyze sales conversations using AI to detect objections, buying signals, summaries, and next actions."
)

# --------------------------------
# SIDEBAR
# --------------------------------
st.sidebar.title("📌 About")

st.sidebar.info(
    """
AI-powered assistant that analyzes sales conversations and provides:

- Conversation summaries
- Client objections
- Buying signals
- Suggested next actions
- AI-generated sales replies
"""
)

# --------------------------------
# USER INPUT
# --------------------------------
transcript = st.text_area(
    "Sales Conversation",
    height=300,
    placeholder="Paste sales conversation here..."
)

# --------------------------------
# ANALYZE BUTTON
# --------------------------------
if st.button("Analyze Conversation"):

    if transcript:

        with st.spinner("Analyzing conversation..."):

            prompt = f"""
Analyze this sales conversation professionally.

Format the response clearly using markdown.

Include:

# 📌 Conversation Summary

# 🚧 Client Objections

# 💡 Buying Signals

# ✅ Suggested Next Action

# 🗣 Recommended Sales Reply

Conversation:
{transcript}
"""

            try:

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                result = response.choices[0].message.content

                st.subheader("📊 AI Analysis")
                st.markdown(result)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please paste a conversation.")

# --------------------------------
# FOOTER
# --------------------------------
st.markdown("---")

st.caption(
    "Built with Python, Streamlit, Groq API, and Prompt Engineering"
)