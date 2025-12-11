from crewai import Agent
from groq import Groq
import os


class SEOAgent:
    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def create_agent(self):
        return Agent(
            role="SEO & Hashtag Specialist",
            goal="Optimize LinkedIn posts for maximum visibility and engagement through strategic hashtag usage and SEO best practices",
            backstory="""You are an SEO expert specializing in social media optimization, particularly for LinkedIn. 
            You understand the LinkedIn algorithm, hashtag trends, and how to optimize content for maximum reach. 
            You know which hashtags perform well in different industries and how to structure posts for better visibility.""",
            verbose=True,
            allow_delegation=False,
            llm=None,  # Using Groq client directly
            max_iter=3,
            memory=True
        )
