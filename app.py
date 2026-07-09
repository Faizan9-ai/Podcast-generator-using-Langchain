
import os
import re
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv
from gtts import gTTS

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate


load_dotenv()
os.makedirs("outputs", exist_ok=True)


st.set_page_config(
    page_title="AI Podcast Generator",
    page_icon="🎙️",
    layout="centered"
)

st.title("🎙️ AI Podcast Generator using LangChain")
st.write("Generate a podcast script and convert it into narrated MP3 audio.")


topic = st.text_input(
    "Enter Podcast Topic",
    placeholder="Example: The Rise of Automation"
)

duration = st.selectbox(
    "Podcast Duration",
    ["Short - 2 minutes", "Medium - 5 minutes", "Long - 8 minutes"]
)

tone = st.selectbox(
    "Narration Tone",
    ["Professional", "Conversational", "Motivational", "Educational"]
)

language = st.selectbox(
    "Audio Language",
    ["English", "Hindi"]
)

generate_btn = st.button("Generate Podcast")


def clean_filename(text):
    text = re.sub(r"[^a-zA-Z0-9]+", "_", text)
    return text.strip("_").lower()


def generate_script(topic, duration, tone):
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        st.error("GOOGLE_API_KEY not found. Check your .env file.")
        return None

    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash-lite",
            temperature=0.4,
            max_output_tokens=500,
            google_api_key=api_key
        )

        prompt = PromptTemplate(
            input_variables=["topic", "duration", "tone"],
            template="""
You are a professional podcast script writer.

Generate a short podcast script on the topic: {topic}

Podcast duration: {duration}
Tone: {tone}

Structure:
1. Podcast Title
2. Intro
3. Main Discussion
4. Real-world Example
5. Key Takeaways
6. Outro

Write in a natural spoken style.
Avoid markdown symbols like *, #, -, or bullet points.
Keep it concise.
"""
        )

        chain = prompt | llm

        response = chain.invoke({
            "topic": topic,
            "duration": duration,
            "tone": tone
        })

        return response.content

    except Exception as e:
        st.error(f"Gemini API Error: {e}")
        return None


def convert_text_to_audio(script, topic, language):
    lang_code = "hi" if language == "Hindi" else "en"

    filename = f"{clean_filename(topic)}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"
    audio_path = os.path.join("outputs", filename)

    try:
        tts = gTTS(text=script, lang=lang_code, slow=False)
        tts.save(audio_path)
        return audio_path

    except Exception as e:
        st.error(f"Audio generation error: {e}")
        return None


if generate_btn:
    if not topic.strip():
        st.error("Please enter a podcast topic.")
    else:
        with st.spinner("Generating podcast script..."):
            script = generate_script(topic, duration, tone)

        if script:
            st.subheader("Generated Podcast Script")
            st.text_area("Script", script, height=350)

            with st.spinner("Converting script to audio..."):
                audio_file = convert_text_to_audio(script, topic, language)

            if audio_file:
                st.success("Podcast generated successfully!")

                st.subheader("Listen to Podcast")
                st.audio(audio_file, format="audio/mp3")

                with open(audio_file, "rb") as file:
                    st.download_button(
                        label="Download Podcast MP3",
                        data=file,
                        file_name=os.path.basename(audio_file),
                        mime="audio/mpeg"
                    )
        else:
            st.warning("Script was not generated. Check API key, model name, or quota.")