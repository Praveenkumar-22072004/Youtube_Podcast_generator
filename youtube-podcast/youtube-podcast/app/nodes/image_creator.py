import os
import requests
from PIL import Image
from io import BytesIO

def generate_image(topic: str, output_file="output/image.jpg") -> str:
    """
    Fetches a random relevant image from Unsplash based on the topic.
    Saves it as 'output/image.jpg' (or a custom path) and returns the file path.
    """
    # Ensure the output directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # Get Unsplash API key from environment variables
    access_key = os.getenv("UNSPLASH_ACCESS_KEY")
    if not access_key:
        raise ValueError("Please set the UNSPLASH_ACCESS_KEY environment variable.")

    # Construct the Unsplash API URL
    url = f"https://api.unsplash.com/photos/random?query={topic}&orientation=landscape&client_id={access_key}"

    # Fetch the random image data
    response = requests.get(url)
    if response.status_code != 200:
        raise RuntimeError(f"Unsplash API error: {response.status_code}, {response.text}")

    data = response.json()

    # Get the regular-size image URL
    image_url = data.get("urls", {}).get("regular")
    if not image_url:
        raise RuntimeError("Could not find a valid image URL in Unsplash response.")

    # Download and save the image
    img_response = requests.get(image_url)
    img = Image.open(BytesIO(img_response.content))
    img.save(output_file)

    print(f"[INFO] Downloaded image from Unsplash: {image_url}")
    return output_file

# Example usage
if __name__ == "__main__":
    generate_image("nature")
