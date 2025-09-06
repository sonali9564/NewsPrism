import os
import streamlit as st
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from transformers import pipeline
import google.generativeai as genai

# ----------------------------
# Load API key
# ----------------------------
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ----------------------------
# Sentiment model (lightweight)
# ----------------------------
sentiment_analyzer = pipeline("sentiment-analysis")

# ----------------------------
# Mock article fallback
# ----------------------------
MOCK_ARTICLE = """This is a sample article used when URL fetching fails.
It highlights both positive and negative aspects of a situation so that
we can test sentiment analysis and Gemini insights in any environment."""


# ----------------------------
# Helper functions
# ----------------------------
def fetch_article_text(url: str) -> str:
    """Fetch article content with BeautifulSoup. Fallback to mock if fails."""
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        html = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(html.text, "html.parser")
        paragraphs = " ".join([p.get_text() for p in soup.find_all("p")])
        if paragraphs.strip():
            return paragraphs
    except Exception:
        pass
    return MOCK_ARTICLE


def analyze_sentiment(text: str):
    """Run sentiment analysis (shortened for speed)."""
    snippet = text[:512]
    return sentiment_analyzer(snippet)[0]


def analyze_with_gemini(text: str, persona: str, focus: str, question: str = None):
    """Query Gemini for concise analysis using gemini-2.5-pro."""
    if question:
        prompt = f"""
        You are Newsight AI. Based on this article, answer concisely:
        Article:
        {text[:1200]}

        Question: {question}
        Answer in max 4 sentences.
        """
    else:
        prompt = f"""
        Provide a concise {focus} (max 5 bullet points).
        Tailor for persona: {persona}.
        Article:
        {text[:1200]}
        """
    try:
        model = genai.GenerativeModel("gemini-2.5-pro")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"[Gemini API error] {str(e)}"


# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(page_title="NewsPrism", layout="wide")

# Title and tagline
st.markdown("<h1 style='text-align: center;'>🌐✨ NewsPrism ✨🌐</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: black;'>💡📰 Turning Headlines into Next-Level Insights with Your AI-Powered Lens 📰🔍</h3>",
            unsafe_allow_html=True)

# About this app expander
with st.expander("**About this app**", expanded=False):
    st.markdown("""
    🌐 **App Name:** NewsPrism  
    💡 **Purpose:** Quickly analyze any news/article URL to get insights on sentiment, emotion, bias, and persona-specific takeaways.  
    🤖 **LLM Model Used:** Gemini-2.5-Pro  

    **Key Features:**  
    - Summarizes articles and extracts key points instantly.  
    - Shows sentiment and emotional undertones.  
    - Detects bias and one-sided reporting.  
    - Provides persona-specific insights.  
    - Interactive Q&A for fast, context-based answers.  
    """)


# Inputs
url = st.text_input("**Enter any news/article URL**")
persona = st.selectbox("**Choose your persona**", ["General Reader", "Researcher", "Investor", "Student"])

# Initialize session state
if "article_text" not in st.session_state:
    st.session_state.article_text = ""
if "precomputed" not in st.session_state:
    st.session_state.precomputed = {}
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ----------------------------
# Analyze button
# ----------------------------
if st.button("Analyze") and url:
    with st.spinner("Fetching and analyzing..."):
        st.session_state.article_text = fetch_article_text(url)

        # Precompute all sections once
        st.session_state.precomputed['article'] = " ".join(st.session_state.article_text.split()[:120]) + "..."
        sentiment = analyze_sentiment(st.session_state.article_text)
        st.session_state.precomputed[
            'sentiment'] = f"**Label:** {sentiment['label']} | **Confidence:** {sentiment['score']:.2f}"
        st.session_state.precomputed['emotion'] = analyze_with_gemini(st.session_state.article_text, persona,
                                                                      "emotional drift")
        st.session_state.precomputed['bias'] = analyze_with_gemini(st.session_state.article_text, persona,
                                                                   "bias detection")
        st.session_state.precomputed['insights'] = analyze_with_gemini(st.session_state.article_text, persona,
                                                                       "insights")

# ----------------------------
# Display precomputed analysis (always)
# ----------------------------
if st.session_state.precomputed:
    st.subheader("**📄 Extracted Article**")
    st.write(st.session_state.precomputed['article'])

    st.subheader("**📊 Sentiment Analysis**")
    st.write(st.session_state.precomputed['sentiment'])

    st.subheader("**🎭 Emotion Drift**")
    st.write(st.session_state.precomputed['emotion'])

    st.subheader("**⚖️ Bias Detection**")
    st.write(st.session_state.precomputed['bias'])

    st.subheader("**👥 Persona-Specific Insights**")
    st.write(st.session_state.precomputed['insights'])

# ----------------------------
# 💬 Ask Newsight (Q&A)
# ----------------------------
st.subheader("**💬 Ask NewsPrism**")
user_question = st.text_input("**Ask a question about this article or its analysis:**")

if user_question and st.session_state.article_text:
    with st.spinner("Thinking..."):
        # Determine topic for concise, insightful answer
        q_lower = user_question.lower()
        if any(k in q_lower for k in ["emotion", "drift"]):
            topic = "emotion drift"
        elif "bias" in q_lower:
            topic = "bias"
        elif "sentiment" in q_lower:
            topic = "sentiment"
        elif any(k in q_lower for k in ["insight", "persona"]):
            topic = "persona-specific insights"
        elif any(k in q_lower for k in ["article", "content", "url"]):
            topic = "article summary"
        else:
            topic = None

        if topic:
            prompt_question = f"Provide a concise, insightful answer about {topic} based on the article. Answer in 2-4 sentences. Question: {user_question}"
        else:
            prompt_question = user_question

        answer = analyze_with_gemini(st.session_state.article_text, persona, "Q&A", question=prompt_question)

        # Append to chat history
        st.session_state.chat_history.append((user_question, answer))

# ----------------------------
# Display chat history
# ----------------------------
for i, (q, a) in enumerate(st.session_state.chat_history, 1):
    st.markdown(f"**Q{i}:** {q}")
    st.markdown(f"**A{i}:** {a}")
