# src/content_generator.py
from src.gemini_api import generate_content, generate_image
from src.database import insert_post
import random

def generate_post_content():
    themes = ["Abstract art", "Landscape painting", "Portrait art", "Modern art"]
    theme = random.choice(themes)
    prompt = f"Create an engaging Instagram post description for a {theme} painting."
    description = generate_content(prompt)
    image_path = generate_image(prompt) if True else None  # Placeholder
    audio_path = None  # Placeholder
    insert_post(description, image_path, audio_path)
    return description, image_path, audio_path