from crewai import Agent
from groq import Groq
import os


class ReviewerAgent:
    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def create_agent(self):
        return Agent(
            role="Content Quality Reviewer",
            goal="Review and refine LinkedIn posts to ensure they meet high standards of quality, professionalism, and engagement potential",
            backstory="""You are a meticulous content editor and quality assurance specialist with extensive experience in professional writing. 
            You have an eagle eye for detail, ensuring content is grammatically perfect, professionally appropriate, 
            and optimized for LinkedIn's platform. You focus on clarity, impact, and audience engagement.""",
            verbose=True,
            allow_delegation=False,
            llm=None,  # Using Groq client directly
            max_iter=3,
            memory=True
        )
