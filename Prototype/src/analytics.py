# src/analytics.py
import requests
from config.config import INSTAGRAM_ACCESS_TOKEN, INSTAGRAM_USER_ID
from src.database import insert_analytics, get_db_connection

def update_analytics(post_id):
    if not INSTAGRAM_ACCESS_TOKEN or not INSTAGRAM_USER_ID:
        print("Instagram Access Token or User ID not set. Using placeholder analytics.")
        # Placeholder simulation
        import random
        likes = random.randint(10, 100)
        comments = random.randint(1, 20)
        shares = random.randint(0, 10)
        impressions = random.randint(100, 1000)
        insert_analytics(post_id, likes, comments, shares, impressions)
        return
    
    # Fetch real insights using Graph API
    # Note: Requires media_id, but for simplicity, assume we have it or query recent media
    # In real implementation, store media_id from posting and use it here
    url = f"https://graph.facebook.com/v18.0/{INSTAGRAM_USER_ID}/media"
    params = {
        'access_token': INSTAGRAM_ACCESS_TOKEN,
        'fields': 'id,like_count,comments_count,insights.metric(impressions,reach,engagement)'
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()['data']
        for media in data[:1]:  # Take the latest or specific
            likes = media.get('like_count', 0)
            comments = media.get('comments_count', 0)
            shares = 0  # Not directly available
            impressions = media.get('insights', {}).get('data', [{}])[0].get('values', [{}])[0].get('value', 0)
            insert_analytics(post_id, likes, comments, shares, impressions)
    else:
        print(f"Failed to fetch analytics: {response.text}")

def adapt_content():
    # Placeholder: Analyze past analytics to adapt content themes
    # Query database for engagement rates and adjust themes accordingly
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT AVG(engagement_rate) as avg_engagement FROM analytics")
    result = cursor.fetchone()
    avg_engagement = result['avg_engagement'] if result['avg_engagement'] else 0
    cursor.close()
    conn.close()
    
    # Simple adaptation: If low engagement, switch themes (placeholder logic)
    if avg_engagement < 0.05:  # Example threshold
        print("Low engagement detected. Adapting content themes.")
        # In real system, update content_generator to use different themes
    else:
        print("Engagement is good. Continuing with current themes.")