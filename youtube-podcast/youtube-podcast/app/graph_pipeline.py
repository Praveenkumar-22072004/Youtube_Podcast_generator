from typing import TypedDict, Optional
from langgraph.graph import StateGraph, END

from .nodes.user_input import get_user_topic
from .nodes.content_generator import generate_content
from .nodes.text_to_speech import text_to_speech
from .nodes.image_creator import generate_image
from .nodes.video_creator import create_video
from .nodes.youtube_upload import upload_to_youtube


class PipelineState(TypedDict, total=False):
    topic: str
    generated_text: str
    audio_file: str
    image_file: str
    video_file: str
    video_url: str
    error: Optional[str]


# --- Node wrappers that accept/return state diffs ---

def node_get_topic(state: PipelineState) -> PipelineState:
    topic = state.get("topic") or get_user_topic()
    return {"topic": topic}


def node_generate_content(state: PipelineState) -> PipelineState:
    topic = state["topic"]
    text = generate_content(topic)
    return {"generated_text": text}


def node_tts(state: PipelineState) -> PipelineState:
    text = state["generated_text"]
    audio = text_to_speech(text)
    return {"audio_file": audio}


def node_image(state: PipelineState) -> PipelineState:
    topic = state["topic"]
    image = generate_image(topic)
    return {"image_file": image}


def node_video(state: PipelineState) -> PipelineState:
    audio = state["audio_file"]
    image = state["image_file"]
    topic = state["topic"]
    video = create_video(audio, image, topic)
    return {"video_file": video}


def node_upload(state: PipelineState) -> PipelineState:
    video = state["video_file"]
    title = state["topic"]
    description = state["generated_text"]
    url = upload_to_youtube(video, title, description)
    if not url:
        return {"error": "Upload failed"}
    return {"video_url": url}


def build_graph():
    g = StateGraph(PipelineState)

    # Register nodes
    g.add_node("get_topic", node_get_topic)
    g.add_node("generate_content", node_generate_content)
    g.add_node("tts", node_tts)
    g.add_node("image", node_image)
    g.add_node("video", node_video)
    g.add_node("upload", node_upload)

    # Edges
    g.set_entry_point("get_topic")
    g.add_edge("get_topic", "generate_content")
    g.add_edge("generate_content", "tts")
    g.add_edge("tts", "image")
    g.add_edge("image", "video")
    g.add_edge("video", "upload")
    g.add_edge("upload", END)

    return g.compile()
