# config/config.py
import os

# Gemini API Configuration
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'your_gemini_api_key_here')

# MySQL Database Configuration
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = ''
DB_NAME = 'instagram_marketing'

# Instagram Credentials (for instagrapi, if used)
INSTAGRAM_USERNAME = '_ai_multiverse_'
INSTAGRAM_PASSWORD = 'Artificial9011@'

# Instagram Graph API (Official)
INSTAGRAM_ACCESS_TOKEN = os.getenv('INSTAGRAM_ACCESS_TOKEN', 'your_access_token_here')
INSTAGRAM_USER_ID = os.getenv('INSTAGRAM_USER_ID', '_ai_multiverse_')

# Other settings
POST_INTERVAL_HOURS = 4
IMAGE_GENERATION_ENABLED = True  # Placeholder, integrate real API
AUDIO_GENERATION_ENABLED = False  # Placeholder