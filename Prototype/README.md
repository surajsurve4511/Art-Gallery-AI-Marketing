# Automated Instagram Marketing System for Paintings

This system automates posting on Instagram for promoting paintings using the official Instagram Graph API. It uses Gemini API for content generation, MySQL for data storage, and provides options for user inputs.

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Set up MySQL database and run `database/schema.sql`.
3. Configure `config/config.py` with your Gemini API key, MySQL credentials, and Instagram Graph API access token and user ID.
   - To get Instagram Graph API access:
     - Create a Facebook app at https://developers.facebook.com/
     - Add Instagram Basic Display or Graph API product.
     - Generate access token and get user ID for your Instagram Business account.
     - Set environment variables: INSTAGRAM_ACCESS_TOKEN and INSTAGRAM_USER_ID.
4. For posting, ensure images are hosted URLs (local files not supported directly; upload to a server or use Facebook upload).
5. Run `python main.py` for automated posting.
6. Run `python src/app.py` for the web UI to add custom posts.

## Features

- Automated content generation with Gemini API.
- Official Instagram Graph API for posting and analytics.
- MySQL database for posts and analytics.
- User input via web UI or Excel (user_posts.xlsx).
- Scheduling with APScheduler.
- Basic adaptive analytics.

Note: Requires Instagram Business account linked to Facebook page for full functionality. Audio not supported.