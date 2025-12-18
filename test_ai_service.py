import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app.core.ai_service import ai_service

async def test_ai_service():
    print("Testing AI Service...")
    
    # Test with sample inputs
    topic = "AI Innovation"
    tone = "professional"
    audience = "tech professionals"
    
    print(f"Generating post for topic: {topic}, tone: {tone}, audience: {audience}")
    
    try:
        result = await ai_service.generate_linkedin_post(topic, tone, audience)
        print("Generated post:")
        print("-" * 50)
        print(result)
        print("-" * 50)
        
        # Check if it's a sample post or actual AI-generated content
        if "New Insights on" in result or "The Future of" in result or "Transforming" in result:
            print("⚠️  Info: This is sample/dummy content (no API keys configured)")
            print("💡 To get real AI-generated content, configure API keys in backend/.env")
        else:
            print("✅ Success: This is real AI-generated content")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_ai_service())