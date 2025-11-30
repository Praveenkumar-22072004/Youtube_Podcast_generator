import os
import streamlit as st
from app.graph_pipeline import build_graph, PipelineState

st.set_page_config(page_title="YouTube Podcast Generator", page_icon="🎙️", layout="centered")

st.title("YouTube Podcast Generator")
st.caption("Interactive UI powered by Streamlit. This runs your Python pipeline and returns the YouTube link.")

with st.sidebar:
    st.header("Environment")
    st.write("Make sure the following are set in your .env:")
    st.code("""
GROQ_API_KEY=...
UNSPLASH_ACCESS_KEY=...
# For first-time YouTube upload OAuth, you will be prompted in a browser.
YOUTUBE_CLIENT_SECRET_FILE=full\\path\\to\\client_secret.json
""", language="text")

st.divider()

# Build LangGraph once per session
@st.cache_resource
def get_graph():
    return build_graph()

graph = get_graph()

# Inputs
with st.form("podcast_form"):
    topic = st.text_input("Topic", placeholder="e.g. Latest AI news")
    submitted = st.form_submit_button("Generate & Upload")

if submitted:
    if not topic.strip():
        st.error("Please enter a topic.")
    else:
        st.info("Running pipeline. This can take a few minutes (TTS, image, video, upload)...")
        try:
            initial_state: PipelineState = {"topic": topic.strip()}
            final_state = graph.invoke(initial_state)
            video_url = final_state.get("video_url")
            error = final_state.get("error")
            if video_url:
                st.success("Upload complete!")
                st.write("YouTube Link:")
                st.code(video_url, language="text")
                st.link_button("Open on YouTube", video_url)
            else:
                st.error(error or "Upload failed. Check logs.")
        except Exception as e:
            st.exception(e)
st.divider()

st.markdown("""
### How it works
1. Generates a podcast script from your topic using `app/nodes/content_generator.py`.
2. Converts it to speech via `app/nodes/text_to_speech.py`.
3. Fetches an image in `app/nodes/image_creator.py`.
4. Composes a video in `app/nodes/video_creator.py`.
5. Uploads to YouTube in `app/nodes/youtube_upload.py`.
""")
