# 🎙️ AI Podcast Generator using LangChain & Google Gemini 


#### Live demo deployed  Link - https://podcast-generator-using-langchain-01.streamlit.app/

An AI-powered Podcast Generator that creates high-quality podcast scripts from any topic using Google's Gemini LLM and converts them into natural-sounding speech using Google Text-to-Speech (gTTS). Built with Streamlit for an interactive web interface.

---

## 📌 Project Overview

Creating engaging podcast content manually can be time-consuming. This application automates the entire workflow by generating podcast scripts using Generative AI and converting them into downloadable audio files.

Users can customize:

- 🎯 Podcast Topic
- ⏱ Podcast Duration
- 🎭 Narration Tone
- 🌍 Language

The application then generates a podcast script and converts it into an MP3 audio file.

---

# 🚀 Features

- AI-generated podcast scripts
- Google Gemini LLM integration
- Text-to-Speech audio generation
- Multiple narration styles
- Custom podcast duration
- Multiple language support
- Interactive Streamlit UI
- Download generated audio
- Simple and responsive interface

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| Streamlit | Web Application |
| LangChain | LLM Framework |
| Google Gemini | Large Language Model |
| gTTS | Text-to-Speech |
| Python Dotenv | Environment Variables |

---

# 📂 Project Structure

```
podcast_generator_langchain/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── outputs/
└── README.md
```

---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/Faizan9-ai/Podcast-generator-using-Langchain.git
```

Move into the project

```bash
cd Podcast-generator-using-Langchain
```

Create a virtual environment

```bash
python -m venv venv
```

Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```env
GOOGLE_API_KEY=YOUR_GOOGLE_GEMINI_API_KEY
```

Get your API key from

https://aistudio.google.com/app/apikey

---

# ▶ Running the Application

Run Streamlit

```bash
streamlit run app.py
```

Application opens at

```
http://localhost:8501
```

---

# 📖 How It Works

1. User enters a podcast topic.
2. Selects duration.
3. Chooses narration tone.
4. Chooses language.
5. LangChain sends prompt to Google Gemini.
6. Gemini generates a structured podcast script.
7. gTTS converts the script into speech.
8. Audio is saved in the outputs folder.
9. User can listen and download the podcast.

---

# 🧠 AI Workflow

```
User Input
      │
      ▼
Prompt Engineering
      │
      ▼
LangChain
      │
      ▼
Google Gemini
      │
      ▼
Generated Podcast Script
      │
      ▼
Google Text-to-Speech
      │
      ▼
MP3 Audio File
      │
      ▼
Streamlit Interface
```

---

# 📦 Requirements

```
streamlit
langchain
langchain-google-genai
python-dotenv
gtts
```

---

# 🎯 Sample Use Cases

- Educational Podcasts
- AI & Technology Podcasts
- Business Podcasts
- Interview Preparation
- News Summaries
- Research Summaries
- Learning Material
- Story Narration

---

# 📸 Screenshots

### Home Page

> Add screenshot here

### Generated Podcast

> Add screenshot here

### Audio Output

> Add screenshot here

---

# 🌟 Future Improvements

- ElevenLabs Voice Integration
- Azure Speech Integration
- Voice Selection
- Podcast Cover Image Generation
- Podcast History
- Download PDF Script
- Multi-Agent Podcast Generation
- RAG-based Podcast Creation
- Docker Support
- Cloud Deployment
- Authentication
- User Dashboard

---

# 🚀 Deployment

The application can be deployed using:

- Streamlit Community Cloud
- Render
- Railway
- Hugging Face Spaces
- Docker
- AWS EC2

---

# 📈 Skills Demonstrated

- Generative AI
- Prompt Engineering
- LangChain
- Google Gemini API
- Streamlit
- Python Development
- AI Application Development
- Text-to-Speech
- Environment Variable Management
- API Integration

---

# 👨‍💻 Author

**Mohammed Faizan Sayeed**

AI Engineer | Machine Learning Engineer | Generative AI Developer

GitHub:
https://github.com/Faizan9-ai

LinkedIn:
https://linkedin.com/in/faizansayeed

Portfolio:
https://faizansayeed.netlify.app

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

---

# 📄 License

This project is intended for educational and portfolio purposes.
