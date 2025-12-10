from app.config.settings import settings
import openai
from typing import Optional
import asyncio

class AIService:
    def __init__(self):
        if settings.AI_API_KEY:
            self.client = openai.OpenAI(api_key=settings.AI_API_KEY)
        else:
            self.client = None
    
    async def generate_linkedin_post(self, topic: str, tone: str, audience: str, url: Optional[str] = None) -> str:
        """
        Generate a LinkedIn post using AI based on the provided parameters.
        """
        if not self.client:
            return "AI service not configured. Please set AI_API_KEY in environment variables."
        
        # Create the prompt for the AI
        system_prompt = """You are a LinkedIn marketing expert. Create engaging LinkedIn posts that drive engagement and conversions.
        
Guidelines:
- Hook in first line to stop scrolling
- Keep posts concise and scannable
- Use line breaks for readability
- Include 3-5 relevant hashtags at the end
- Add a clear CTA
- Use emojis strategically (1-3 per post)
- Make it valuable and actionable
- Tone should match the requested style"""

        user_prompt = f"""Create a LinkedIn post about: {topic}
Tone: {tone}
Target Audience: {audience}
{f"Reference URL: {url}" if url else ""}

Generate a complete, ready-to-post LinkedIn message."""

        try:
            # Use asyncio to run the synchronous OpenAI call in a thread pool
            response = await asyncio.get_event_loop().run_in_executor(
                None,
                lambda: self.client.chat.completions.create(
                    model=settings.AI_MODEL,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.7,
                    max_tokens=500
                )
            )
            
            generated_post = response.choices[0].message.content.strip()
            return generated_post
            
        except Exception as e:
            print(f"Error generating content: {str(e)}")
            return f"Error generating content: {str(e)}"

# Global instance
ai_service = AIService()