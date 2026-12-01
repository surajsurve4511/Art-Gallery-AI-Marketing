# src/instagram_poster.py
import requests
from config.config import INSTAGRAM_ACCESS_TOKEN, INSTAGRAM_USER_ID

def post_to_instagram(description, image_path=None, audio_path=None):
    if not INSTAGRAM_ACCESS_TOKEN or not INSTAGRAM_USER_ID:
        print("Instagram Access Token or User ID not set. Using placeholder.")
        return
    
    if image_path:
        # Step 1: Create media container
        url = f"https://graph.facebook.com/v18.0/{INSTAGRAM_USER_ID}/media"
        params = {
            'access_token': INSTAGRAM_ACCESS_TOKEN,
            'image_url': image_path,  # Assume image_path is a hosted URL; for local, upload separately
            'caption': description
        }
        response = requests.post(url, params=params)
        if response.status_code == 200:
            container_id = response.json()['id']
            # Step 2: Publish the container
            publish_url = f"https://graph.facebook.com/v18.0/{INSTAGRAM_USER_ID}/media_publish"
            publish_params = {
                'access_token': INSTAGRAM_ACCESS_TOKEN,
                'creation_id': container_id
            }
            publish_response = requests.post(publish_url, params=publish_params)
            if publish_response.status_code == 200:
                print(f"Posted to Instagram! Media ID: {publish_response.json()['id']}")
            else:
                print(f"Publish failed: {publish_response.text}")
        else:
            print(f"Media creation failed: {response.text}")
    else:
        print("No image path provided for posting.")
    
    # Audio not supported in basic Graph API; placeholder
    if audio_path:
        print(f"Audio attachment not implemented: {audio_path}")