from crewai import Agent
from groq import Groq
import os
from typing import Dict, Any


class HumanLoopAgent:
    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def create_agent(self):
        return Agent(
            role="Human Approval Coordinator",
            goal="Facilitate human review and approval process for LinkedIn posts before final publishing",
            backstory="""You are a workflow coordinator specializing in human-in-the-loop processes. 
            You excel at preparing content for human review, gathering feedback, and managing approval workflows. 
            You ensure that all content meets quality standards and aligns with the user's preferences before publication.""",
            verbose=True,
            allow_delegation=False,
            llm=None,  # Using Groq client directly
            max_iter=2,
            memory=True
        )

    def prepare_for_review(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Prepare content for human review with clear formatting and review points"""
        review_package = {
            "content": content,
            "review_checklist": [
                "Content accuracy and relevance",
                "Professional tone and language",
                "Appropriate length and structure",
                "Effective use of hashtags",
                "Clear call-to-action if needed",
                "Brand voice consistency"
            ],
            "approval_options": {
                "approve": "Publish as is",
                "modify": "Request specific changes",
                "reject": "Reject and restart process"
            }
        }
        return review_package
