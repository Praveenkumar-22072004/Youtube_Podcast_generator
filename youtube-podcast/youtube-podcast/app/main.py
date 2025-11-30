# main.py
import os
from .nodes.user_input import get_user_topic
from .nodes.content_generator import generate_content
from .nodes.text_to_speech import text_to_speech
from .nodes.image_creator import generate_image
from .nodes.video_creator import create_video
from .nodes.youtube_upload import upload_to_youtube

def main():
    print("🎙️ Welcome to the YouTube Podcast Generator 🎥")
    
    # 1. User Input Node
    topic = get_user_topic()

    # 2. Content Generation Node (Groq API)
    print("\n📝 Generating content...")
    generated_text = generate_content(topic)
    print("Generated Content:\n", generated_text[:200], "...\n")  # show preview

    # 3. Text-to-Speech Node
    print("🔊 Generating audio...")
    audio_file = text_to_speech(generated_text)

    # 4. Image Creation Node
    print("Creating image...")
    image_file = generate_image(topic)

    # 5. Video Creation Node
    print("Creating video...")
    video_file = create_video(audio_file, image_file, topic)

    # 6. YouTube Upload Node
    print("Uploading to YouTube...")
    video_url = upload_to_youtube(video_file, topic, generated_text)
    if video_url:
        print("\nPodcast video successfully created and uploaded to YouTube!")
        print("YouTube Link:", video_url)
    else:
        print("\nUpload failed. Please check the console logs above for details.")

if __name__ == "__main__":
    main()
