import os
from gtts import gTTS

def text_to_speech(text: str, output_file="output/podcast.mp3") -> str:
    """
    Converts text to speech using gTTS and saves it as an MP3 file.

    Args:
        text (str): The text to convert.
        output_file (str): Path to save the audio file.

    Returns:
        str: Path to the generated audio file.
    """
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # Generate TTS audio
    tts = gTTS(text=text, lang="en", slow=False)
    tts.save(output_file)

    return output_file
