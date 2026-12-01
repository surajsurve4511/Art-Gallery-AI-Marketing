-- database/schema.sql
CREATE DATABASE IF NOT EXISTS instagram_marketing;

USE instagram_marketing;

CREATE TABLE IF NOT EXISTS posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    description TEXT,
    image_path VARCHAR(255),
    audio_path VARCHAR(255),
    scheduled_time DATETIME,
    posted BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS analytics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    post_id INT,
    likes INT,
    comments INT,
    shares INT,
    impressions INT,
    engagement_rate FLOAT,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (post_id) REFERENCES posts(id)
);