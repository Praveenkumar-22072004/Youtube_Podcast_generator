import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def generate_content(topic: str) -> str:
    """
    Generates a natural, conversational podcast script for a given topic.
    Follows a spoken-flow style: Introduction, 3-4 key points, Closing summary.
    Avoids filler words and unnatural emphasis.
    Adds a friendly call-to-action to like and subscribe at the end.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set. Please set it in your environment or .env file.")

    client = Groq(api_key=api_key)

    prompt = f"""
    Create a podcast script of 350-400 words for the topic: {topic}.
    Make it sound like a person speaking naturally to listeners, not reading from a page.
    Follow this flow:
    1. Introduction: Greet the audience and introduce the topic in a friendly tone.
    2. Key points: Discuss 3-4 main points in a clear, conversational style.
    3. Closing: Summarize, reflect on key takeaways, thank listeners, and invite them to like and subscribe.
    
    Guidelines:
    - Do not use asterisks, bold, or any special formatting
    - Avoid filler words and repetition
    - Keep sentences simple, natural, and engaging
    - Make it feel like a live conversation with the audience
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=1000
    )

    return response.choices[0].message.content.strip()


