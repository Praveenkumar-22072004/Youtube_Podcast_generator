import re
import os
import subprocess
import sys
from pathlib import Path

import streamlit as st

# Discover backend venv Python (where your pipeline runs)
def discover_backend_python() -> str:
    cwd = Path.cwd()
    candidates = [
        cwd / "venv" / "Scripts" / "python.exe",                # project/venv
        cwd.parent / "venv" / "Scripts" / "python.exe",         # parent/venv
        cwd.parent.parent / "venv" / "Scripts" / "python.exe",  # grandparent/venv
    ]
    for p in candidates:
        if p.exists():
            return str(p.resolve())
    return ""

BACKEND_PYTHON = discover_backend_python()
PIPELINE_MODULE = "app.run_graph"

st.set_page_config(page_title="YouTube Podcast Generator", page_icon="🎙️", layout="centered")
st.caption("Streamlit UI (separate venv) calling your backend pipeline via subprocess.")

with st.sidebar:
    st.header("Setup")
    st.markdown("""
    - This UI runs in its own lightweight environment with Streamlit only.
    - It invokes your existing backend venv to avoid dependency conflicts.
    - Make sure your backend venv is set up and `.env` is configured.
    """)
    default_backend = BACKEND_PYTHON or str((Path.cwd() / "venv" / "Scripts" / "python.exe").resolve())
    BACKEND_PYTHON = st.text_input("Backend Python (venv)", value=default_backend)
    st.code(
        f"Backend: {BACKEND_PYTHON}\nRun: -m {PIPELINE_MODULE} --topic \"Your topic\"",
        language="text",
    )

with st.form("podcast_form"):
    topic = st.text_input("Topic", placeholder="e.g. Latest AI news")
    submitted = st.form_submit_button("Generate & Upload")
    if not topic.strip():
        st.error("Please enter a topic.")
    else:
        st.info("Running backend pipeline... This may take a few minutes.")
        cmd = [BACKEND_PYTHON, "-m", PIPELINE_MODULE, "--topic", topic.strip()]
        st.code(" ".join(cmd), language="bash")
        try:
            env = os.environ.copy()
            env["PYTHONIOENCODING"] = "utf-8"
            proc = subprocess.run(cmd, capture_output=True, text=True, cwd=str(Path.cwd()), env=env)
            stdout = proc.stdout
            stderr = proc.stderr
            rc = proc.returncode

            with st.expander("Backend stdout"):
                st.text(stdout or "<empty>")
            if stderr:
                with st.expander("Backend stderr"):
                    st.text(stderr)

            # Try to extract YouTube link from stdout
            m = re.search(r"https?://www\.youtube\.com/watch\?v=[\w-]+", stdout or "")
            if m:
                url = m.group(0)
                st.success("Upload complete!")
                st.code(url, language="text")
                st.link_button("Open on YouTube", url)
            else:
                if rc == 0:
                    st.warning("Pipeline finished but no YouTube link was detected in output. Please check logs above.")
                else:
                    st.error(f"Pipeline failed with exit code {rc}. See logs above.")
        except Exception as e:
            st.exception(e)

st.divider()
st.markdown("""
### Why two environments?
- Streamlit currently conflicts with the protobuf/grpc stack your backend uses.
- To avoid breaking a working backend, this UI calls the backend as a separate process.
- You still get a full clickable UI, and your existing OAuth/token flow keeps working.
""")
