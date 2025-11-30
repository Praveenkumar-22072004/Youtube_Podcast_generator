import re

def sanitize_filename(text: str) -> str:
    """Remove invalid characters for file names"""
    return re.sub(r'[\\/*?:"<>|]', "", text)
