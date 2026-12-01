"""
Advanced Gemini API integration for generating Instagram content and images.
"""
import os
import requests
import google.generativeai as genai
from typing import Tuple, Dict, List
import json
from PIL import Image, ImageDraw, ImageFont
import io
import base64
from src.content.categories import ContentItem, ContentCategory, CONTENT_TEMPLATES

class GeminiContentGenerator:
    def __init__(self):
        self.api_key = os.getenv('GEMINI_API_KEY')
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-pro')
            self.vision_model = genai.GenerativeModel('gemini-pro-vision')
    
    def generate_post_content(self, content_item: ContentItem) -> Dict:
        """Generate Instagram post content based on content item"""
        try:
            # Get template for category
            template_config = CONTENT_TEMPLATES.get(content_item.category, CONTENT_TEMPLATES[ContentCategory.AI_NEWS])
            
            # Create prompt for Gemini
            prompt = f"""
            Create an engaging Instagram post for an AI education account based on this content:
            
            Title: {content_item.title}
            Description: {content_item.description}
            Category: {content_item.category.value}
            Source: {content_item.source_url}
            
            Requirements:
            1. Write a compelling caption (150-200 words) that:
               - Hooks the audience in the first line
               - Explains the key value/benefit
               - Includes a call-to-action
               - Uses emojis strategically
               - Maintains educational yet exciting tone
            
            2. Suggest 10 relevant hashtags
            
            3. Create an engaging question to boost comments
            
            4. Provide image description for AI image generation
            
            Return as JSON with keys: caption, hashtags, question, image_description
            """
            
            response = self.model.generate_content(prompt)
            
            # Parse response
            try:
                result = json.loads(response.text)
            except:
                # Fallback if JSON parsing fails
                result = {
                    "caption": self.create_fallback_caption(content_item),
                    "hashtags": template_config["hashtags"],
                    "question": "What are your thoughts on this? 💭",
                    "image_description": f"Modern AI technology illustration representing {content_item.title}"
                }
            
            return result
            
        except Exception as e:
            print(f"Error generating content with Gemini: {e}")
            return self.create_fallback_content(content_item)
    
    def create_fallback_caption(self, content_item: ContentItem) -> str:
        """Create fallback caption if Gemini fails"""
        template_config = CONTENT_TEMPLATES.get(content_item.category, CONTENT_TEMPLATES[ContentCategory.AI_NEWS])
        hashtags_str = " ".join(template_config["hashtags"])
        
        return template_config["template"].format(
            title=content_item.title,
            description=content_item.description[:150] + "...",
            hashtags=hashtags_str,
            source_url=content_item.source_url
        )
    
    def create_fallback_content(self, content_item: ContentItem) -> Dict:
        """Create complete fallback content"""
        template_config = CONTENT_TEMPLATES.get(content_item.category, CONTENT_TEMPLATES[ContentCategory.AI_NEWS])
        
        return {
            "caption": self.create_fallback_caption(content_item),
            "hashtags": template_config["hashtags"],
            "question": "What do you think about this? Share your thoughts! 💭",
            "image_description": f"AI technology illustration for {content_item.category.value}"
        }
    
    def generate_image_prompt(self, content_item: ContentItem, style: str = "modern") -> str:
        """Generate detailed image prompt for AI image generation"""
        base_prompt = f"""
        Create a {style} digital illustration for an Instagram post about:
        {content_item.title}
        
        Style requirements:
        - Clean, professional design
        - Vibrant colors (blues, purples, greens)
        - AI/tech aesthetic
        - Instagram-friendly 1:1 aspect ratio
        - Include subtle tech elements (circuits, neural networks, data flows)
        - Typography-friendly space for overlay text
        - High contrast and readability
        """
        
        # Customize based on category
        if content_item.category == ContentCategory.AI_NEWS:
            base_prompt += "\n- News/breaking theme with dynamic elements"
        elif content_item.category == ContentCategory.EDUCATION:
            base_prompt += "\n- Educational theme with book/learning elements"
        elif content_item.category == ContentCategory.TOOLS:
            base_prompt += "\n- Tool/productivity theme with interface elements"
        elif content_item.category == ContentCategory.OPPORTUNITIES:
            base_prompt += "\n- Growth/opportunity theme with upward arrows"
        
        return base_prompt
    
    def create_text_overlay_image(self, background_color: tuple, text: str, size: tuple = (1080, 1080)) -> Image.Image:
        """Create a simple text overlay image"""
        img = Image.new('RGB', size, background_color)
        draw = ImageDraw.Draw(img)
        
        # Try to use a nice font, fallback to default
        try:
            font = ImageFont.truetype("arial.ttf", 60)
            title_font = ImageFont.truetype("arial.ttf", 80)
        except:
            font = ImageFont.load_default()
            title_font = ImageFont.load_default()
        
        # Add gradient background effect
        for y in range(size[1]):
            gradient_color = (
                max(0, background_color[0] - int(y * 0.1)),
                max(0, background_color[1] - int(y * 0.1)),
                max(0, background_color[2] - int(y * 0.1))
            )
            draw.line([(0, y), (size[0], y)], fill=gradient_color)
        
        # Add text with word wrapping
        words = text.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = ' '.join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            if bbox[2] - bbox[0] <= size[0] - 100:  # 50px margin on each side
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
        
        if current_line:
            lines.append(' '.join(current_line))
        
        # Center text vertically
        total_height = len(lines) * 80
        start_y = (size[1] - total_height) // 2
        
        for i, line in enumerate(lines):
            bbox = draw.textbbox((0, 0), line, font=font)
            text_width = bbox[2] - bbox[0]
            x = (size[0] - text_width) // 2
            y = start_y + (i * 80)
            
            # Add text shadow
            draw.text((x+2, y+2), line, font=font, fill=(0, 0, 0, 128))
            # Add main text
            draw.text((x, y), line, font=font, fill='white')
        
        return img

def generate_image_and_description(topic: str) -> Tuple[str, str]:
    """Main function to generate image and description for Instagram post"""
    generator = GeminiContentGenerator()
    
    # For demo purposes, create a simple content item
    from src.content.categories import ContentItem, ContentCategory
    from datetime import datetime
    import hashlib
    
    content_item = ContentItem(
        title=topic,
        description=f"Latest updates and insights about {topic}",
        category=ContentCategory.AI_NEWS,
        source_url="https://example.com",
        content_hash=hashlib.md5(topic.encode()).hexdigest(),
        engagement_score=0.8,
        created_at=datetime.now().isoformat(),
        tags=["ai", "technology", "innovation"]
    )
    
    # Generate content
    post_content = generator.generate_post_content(content_item)
    
    # Create simple image (in production, use real AI image generation)
    colors = [(64, 123, 255), (123, 64, 255), (255, 64, 123), (64, 255, 123)]
    background_color = colors[hash(topic) % len(colors)]
    
    img = generator.create_text_overlay_image(background_color, topic[:50])
    
    # Save image
    image_path = "generated_image.png"
    img.save(image_path)
    
    # Format final description
    final_description = f"{post_content['caption']}\n\n{post_content['question']}\n\n{' '.join(post_content['hashtags'])}"
    
    return image_path, final_description
