from crewai import Agent
from groq import Groq
import os
from datetime import datetime, timedelta


class ScheduleAgent:
    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def create_agent(self):
        return Agent(
            role="Content Scheduling Strategist",
            goal="Determine the optimal timing and scheduling strategy for LinkedIn posts to maximize engagement and reach",
            backstory="""You are a social media scheduling expert with deep knowledge of LinkedIn's algorithm and user behavior patterns. 
            You understand the best times to post for different industries, time zones, and audience segments. 
            You excel at creating strategic posting schedules that maximize visibility and engagement.""",
            verbose=True,
            allow_delegation=False,
            llm=None,  # Using Groq client directly
            max_iter=3,
            memory=True
        )

    def get_optimal_posting_times(self):
        """Returns optimal posting times based on general LinkedIn best practices"""
        return {
            "weekdays": {
                "morning": ["8:00 AM", "9:00 AM", "10:00 AM"],
                "lunch": ["12:00 PM", "1:00 PM"],
                "evening": ["4:00 PM", "5:00 PM", "6:00 PM"]
            },
            "best_days": ["Tuesday", "Wednesday", "Thursday"],
            "avoid_times": ["Friday afternoon", "Weekends", "Early morning before 7 AM"]
        }
