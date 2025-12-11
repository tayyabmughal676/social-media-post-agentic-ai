from crewai import Crew, Task
from agents.research_agent import ResearchAgent
from agents.compile_agent import CompileAgent
from agents.seo_agent import SEOAgent
from agents.reviewer_agent import ReviewerAgent
from agents.schedule_agent import ScheduleAgent
from agents.human_loop_agent import HumanLoopAgent
from agents.publish_agent import PublishAgent
from typing import Dict, Any
import asyncio


class LinkedInPostWorkflow:
    def __init__(self):
        self.research_agent = ResearchAgent().create_agent()
        self.compile_agent = CompileAgent().create_agent()
        self.seo_agent = SEOAgent().create_agent()
        self.reviewer_agent = ReviewerAgent().create_agent()
        self.schedule_agent = ScheduleAgent().create_agent()
        self.human_loop_agent = HumanLoopAgent().create_agent()
        self.publish_agent = PublishAgent().create_agent()

        self.crew = Crew(
            agents=[
                self.research_agent,
                self.compile_agent,
                self.seo_agent,
                self.reviewer_agent,
                self.schedule_agent,
                self.human_loop_agent,
                self.publish_agent
            ],
            verbose=True,
            process="sequential"
        )

    def create_tasks(self, topic: str) -> list:
        """Create all tasks for the LinkedIn post creation workflow"""

        # Task 1: Research
        research_task = Task(
            description=f"""Conduct comprehensive research on the topic: '{topic}'
            
            Your research should include:
            1. Current trends and statistics related to this topic
            2. Key talking points and insights that would interest professionals
            3. Relevant data, case studies, or examples
            4. Industry perspectives and expert opinions
            5. Target audience considerations for LinkedIn
            
            Provide a comprehensive research summary that will be used for content creation.""",
            agent=self.research_agent,
            expected_output="A detailed research report containing key findings, statistics, trends, and insights about the topic."
        )

        # Task 2: Content Compilation
        compile_task = Task(
            description=f"""Based on the research findings, create a compelling LinkedIn post about '{topic}'
            
            The post should:
            1. Have a strong hook to grab attention
            2. Provide valuable insights from the research
            3. Be professional yet engaging
            4. Be between 150-300 words for optimal readability
            5. Include relevant examples or stories if applicable
            6. End with a clear call-to-action or thought-provoking question
            
            Focus on creating content that provides genuine value to professionals.""",
            agent=self.compile_agent,
            expected_output="A well-structured LinkedIn post draft with engaging content and clear value proposition."
        )

        # Task 3: SEO Optimization
        seo_task = Task(
            description="""Optimize the LinkedIn post for maximum visibility and engagement
            
            Your optimization should include:
            1. Strategic hashtag selection (3-5 relevant hashtags)
            2. Keyword optimization for LinkedIn search
            3. Formatting recommendations for better readability
            4. Suggestions for mentions or tags if relevant
            5. Engagement optimization tips
            
            Ensure the post follows LinkedIn's best practices for discoverability.""",
            agent=self.seo_agent,
            expected_output="SEO-optimized LinkedIn post with strategic hashtags and formatting recommendations."
        )

        # Task 4: Content Review
        review_task = Task(
            description="""Review and refine the LinkedIn post for quality and professionalism
            
            Review aspects:
            1. Grammar, spelling, and punctuation
            2. Professional tone and language
            3. Clarity and conciseness
            4. Structure and flow
            5. Appropriateness for LinkedIn audience
            6. Overall impact and engagement potential
            
            Provide the final refined version of the post.""",
            agent=self.reviewer_agent,
            expected_output="A polished, professional LinkedIn post ready for scheduling and approval."
        )

        # Task 5: Scheduling Strategy
        schedule_task = Task(
            description="""Determine the optimal scheduling strategy for the LinkedIn post
            
            Consider:
            1. Best posting times for maximum engagement
            2. Target audience's active hours
            3. Industry-specific optimal timing
            4. Content type and urgency considerations
            5. Recommended posting schedule
            
            Provide specific scheduling recommendations with rationale.""",
            agent=self.schedule_agent,
            expected_output="Strategic scheduling recommendations with optimal posting times and rationale."
        )

        # Task 6: Human Review Preparation
        human_loop_task = Task(
            description="""Prepare the LinkedIn post for human review and approval
            
            Your preparation should include:
            1. Clear presentation of the final post
            2. Summary of key decisions made during creation
            3. Highlight of any areas needing human judgment
            4. Approval checklist for the human reviewer
            5. Options for modifications if needed
            
            Make it easy for a human to review and provide feedback.""",
            agent=self.human_loop_agent,
            expected_output="A comprehensive review package ready for human approval with clear options and checklist."
        )

        # Task 7: Final Publishing Preparation (simplified without actual LinkedIn publishing)
        publish_task = Task(
            description="""Prepare the LinkedIn post for final output
            
            Your preparation should include:
            1. Final formatting according to LinkedIn standards
            2. Content optimization summary
            3. Hashtag and mention verification
            4. Final quality checklist
            5. Ready-to-publish content output
            
            Note: This is content preparation only - no actual LinkedIn publishing will be performed.
            Focus on creating perfectly formatted content ready for manual posting.""",
            agent=self.publish_agent,
            expected_output="Publication-ready LinkedIn post content with all formatting and optimization completed."
        )

        return [
            research_task,
            compile_task,
            seo_task,
            review_task,
            schedule_task,
            human_loop_task,
            publish_task
        ]

    async def run_workflow(self, topic: str) -> Dict[str, Any]:
        """Run the complete LinkedIn post creation workflow"""
        try:
            tasks = self.create_tasks(topic)
            result = self.crew.kickoff(tasks=tasks)

            return {
                "status": "success",
                "topic": topic,
                "result": str(result),
                "message": "LinkedIn post workflow completed successfully"
            }
        except Exception as e:
            return {
                "status": "error",
                "topic": topic,
                "error": str(e),
                "message": "LinkedIn post workflow failed"
            }
