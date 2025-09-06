# 🌐✨ NewsPrism ✨🌐

💡📰 **Turning Headlines into Next-Level Insights with Your AI-Powered Lens** 📰🔍

---

## Overview

**NewsPrism** is an AI-powered news and article analysis tool that helps users quickly understand the sentiment, emotional tone, potential bias, and actionable insights from any news article. It leverages **Hugging Face Transformers** for sentiment analysis and **Google Gemini-2.5-Pro** for advanced contextual insights.  

The app is designed to provide concise, persona-specific summaries and interactive Q&A for readers, researchers, investors, and students. With NewsPrism, you can save time, make informed decisions, and uncover hidden nuances in news content.

---

## Key Features

1. **Article Summarization**  
   - Extracts the most important points from any news article.  
   - Provides a clean, easy-to-read summary.  

2. **Sentiment Analysis**  
   - Detects positive, negative, or neutral sentiment.  
   - Provides confidence scores for better understanding.  

3. **Emotion Drift**  
   - Analyzes the emotional trajectory of the article.  
   - Tailors insights based on selected persona (General Reader, Researcher, Investor, Student).  

4. **Bias Detection**  
   - Identifies promotional content or one-sided reporting.  
   - Highlights missing context and potential framing issues.  

5. **Persona-Specific Insights**  
   - Customizes key takeaways based on the user persona.  
   - Helps different readers extract actionable information quickly.  

6. **Interactive Q&A**  
   - Ask questions about the article or its analysis.  
   - Receive concise, insightful answers powered by Gemini AI.  

---

## Technologies Used

- **Streamlit** – Frontend and web app interface  
- **Python Requests & BeautifulSoup** – Fetch and parse article content  
- **Hugging Face Transformers** – Sentiment analysis pipeline  
- **Google Gemini AI (gemini-2.5-pro)** – Contextual insights, emotion, bias, and Q&A  
- **dotenv** – Manage API keys securely  
- **Python 3.10+** – Core programming language  

---

## Installation & Setup

1. **Create a virtual environment**  
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate

pip install -r requirements.txt

GEMINI_API_KEY=YOUR_GEMINI_API_KEY
GEMINI_MODEL=gemini-2.5-pro
CHROMA_DB_DIR=data/chroma
FAISS_DIR=data/faiss
DB_PATH=data/db.sqlite

streamlit run app.py
# Linux/Mac
source .venv/bin/activate
