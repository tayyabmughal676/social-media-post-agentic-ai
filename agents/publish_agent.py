from crewai import Agent
from groq import Groq
import os
from typing import Dict, Any
import json
from datetime import datetime


class PublishAgent:
    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def create_agent(self):
        return Agent(
            role="Content Publishing Manager",
            goal="Manage the final publishing process of LinkedIn posts, ensuring proper formatting and successful publication",
            backstory="""You are a publishing specialist with expertise in LinkedIn's content management system. 
            You understand the technical requirements for successful post publication, including formatting, 
            character limits, and platform-specific best practices. You ensure that content is published 
            successfully and track publication metrics.""",
            verbose=True,
            allow_delegation=False,
            llm=None,  # Using Groq client directly
            max_iter=2,
            memory=True
        )

    def format_for_linkedin(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Format content according to LinkedIn's best practices"""
        formatted_content = {
            "post_text": self._format_post_text(content.get("content", "")),
            "hashtags": content.get("hashtags", []),
            "mentions": content.get("mentions", []),
            "media_urls": content.get("media_urls", []),
            "publishing_options": {
                "share_with_connections": True,
                "notify_connections": False,
                "allow_comments": True
            }
        }
        return formatted_content

    def _format_post_text(self, text: str) -> str:
        """Format text for LinkedIn with proper spacing and structure"""
        # LinkedIn posts work best with short paragraphs
        sentences = text.split('. ')
        formatted_paragraphs = []

        current_paragraph = []
        for sentence in sentences:
            if sentence.strip():
                current_paragraph.append(sentence.strip())
                # Start new paragraph after 2-3 sentences
                if len(current_paragraph) >= 2:
                    formatted_paragraphs.append('. '.join(current_paragraph) + '.')
                    current_paragraph = []

        if current_paragraph:
            formatted_paragraphs.append('. '.join(current_paragraph))

        # Add proper spacing between paragraphs
        return '\n\n'.join(formatted_paragraphs)

    def create_publishing_record(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Create a record of the published content for tracking"""
        record = {
            "post_id": f"linkedin_post_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "content": content,
            "published_at": datetime.now().isoformat(),
            "status": "published",
            "platform": "linkedin"
        }
        return record
