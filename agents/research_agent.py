from crewai import Agent
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from groq import Groq
import os


class ResearchAgent:
    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.search_tool = SerperDevTool()
        self.scrape_tool = ScrapeWebsiteTool()

    def create_agent(self):
        return Agent(
            role="Research Specialist",
            goal="Conduct comprehensive research on the given topic to gather relevant information, trends, and insights for LinkedIn content creation",
            backstory="""You are an expert researcher with deep knowledge of various industries and trends. 
            You excel at finding the most current and relevant information about any topic, 
            identifying key talking points, statistics, and insights that would resonate with a professional audience on LinkedIn.""",
            verbose=True,
            allow_delegation=False,
            llm=None,  # Using Groq client directly
            tools=[self.search_tool, self.scrape_tool],
            max_iter=3,
            memory=True
        )
