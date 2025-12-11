from crewai import Agent
from groq import Groq
import os


class CompileAgent:
    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def create_agent(self):
        return Agent(
            role="Content Compiler & Optimizer",
            goal="Transform research findings into compelling, well-structured LinkedIn posts that engage and provide value to the audience",
            backstory="""You are a skilled content creator and copywriter specializing in LinkedIn content. 
            You have a deep understanding of what makes content perform well on LinkedIn - hooking readers, 
            providing value, maintaining professional tone, and encouraging engagement. 
            You excel at turning complex research into digestible, impactful posts.""",
            verbose=True,
            allow_delegation=False,
            llm=None,  # Using Groq client directly
            max_iter=3,
            memory=True
        )
