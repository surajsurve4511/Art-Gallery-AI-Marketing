# src/scheduler.py
from apscheduler.schedulers.blocking import BlockingScheduler
from src.content_generator import generate_post_content
from src.instagram_poster import post_to_instagram
from src.database import get_pending_posts, mark_post_as_posted, load_user_posts_from_excel
from src.analytics import update_analytics, adapt_content
from config.config import POST_INTERVAL_HOURS

def automated_post():
    # Load user posts from Excel if available
    load_user_posts_from_excel()
    
    posts = get_pending_posts()
    if posts:
        for post in posts:
            post_to_instagram(post['description'], post['image_path'], post['audio_path'])
            mark_post_as_posted(post['id'])
            # Update analytics after posting (placeholder)
            update_analytics(post['id'])
    else:
        generate_post_content()
        automated_post()
    
    # Adapt content based on analytics
    adapt_content()

scheduler = BlockingScheduler()
scheduler.add_job(automated_post, 'interval', hours=POST_INTERVAL_HOURS)
scheduler.start()