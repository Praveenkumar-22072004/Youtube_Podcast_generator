import moviepy.editor as mpy
import os

def create_video(audio_file: str, image_file: str, topic: str, output_file="output/podcast.mp4") -> str:
    """
    Creates a video from a single image and an audio file.
    Ensures audio is included in the final video.

    Args:
        audio_file (str): Path to the audio file.
        image_file (str): Path to the image file.
        topic (str): Topic of the video (used for logging or future enhancements).
        output_file (str, optional): Output video file path. Defaults to "output/podcast.mp4".

    Returns:
        str: Path to the generated video file.
    """
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # Load audio
    audio_clip = mpy.AudioFileClip(audio_file)
    duration = audio_clip.duration

    # Load image and convert to video clip
    image_clip = mpy.ImageClip(image_file, duration=duration)

    # Set audio
    video_clip = image_clip.set_audio(audio_clip)

    # Set fps (required for video encoding)
    video_clip = video_clip.set_fps(24)

    # Write the video file
    video_clip.write_videofile(
        output_file,
        codec="libx264",
        audio_codec="aac",
        temp_audiofile="temp-audio.m4a",
        remove_temp=True
    )

    return output_file
