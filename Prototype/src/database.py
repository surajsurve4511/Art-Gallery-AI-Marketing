# src/database.py
import mysql.connector
from config.config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME
import openpyxl

def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

def insert_post(description, image_path=None, audio_path=None, scheduled_time=None):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "INSERT INTO posts (description, image_path, audio_path, scheduled_time) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (description, image_path, audio_path, scheduled_time))
    conn.commit()
    cursor.close()
    conn.close()

def get_pending_posts():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM posts WHERE posted = FALSE AND scheduled_time <= NOW()")
    posts = cursor.fetchall()
    cursor.close()
    conn.close()
    return posts

def mark_post_as_posted(post_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE posts SET posted = TRUE WHERE id = %s", (post_id,))
    conn.commit()
    cursor.close()
    conn.close()

def insert_analytics(post_id, likes=0, comments=0, shares=0, impressions=0):
    engagement_rate = (likes + comments + shares) / impressions if impressions > 0 else 0
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "INSERT INTO analytics (post_id, likes, comments, shares, impressions, engagement_rate) VALUES (%s, %s, %s, %s, %s, %s)"
    cursor.execute(query, (post_id, likes, comments, shares, impressions, engagement_rate))
    conn.commit()
    cursor.close()
    conn.close()

def load_user_posts_from_excel(file_path='user_posts.xlsx'):
    try:
        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook.active
        for row in sheet.iter_rows(min_row=2, values_only=True):  # Assuming header in row 1
            description, image_path, audio_path, scheduled_time = row
            insert_post(description, image_path, audio_path, scheduled_time)
        print("User posts loaded from Excel.")
    except FileNotFoundError:
        print("user_posts.xlsx not found. Skipping user posts loading.")
    except Exception as e:
        print(f"Error loading user posts: {e}")