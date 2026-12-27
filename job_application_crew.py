#!/usr/bin/env python3
"""
Job Application Crew
"""

import os
from pathlib import Path

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import FileReadTool, MDXSearchTool, ScrapeWebsiteTool, SerperDevTool
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")


@CrewBase
class JobApplicationCrew:
    """Job Application Crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(
        self,
        resume_path,
        job_url,
        github_url,
        personal_writeup,
        output_dir="output",
        config_dir="config",
        model=MODEL_NAME,
    ):
        self.resume_path = resume_path
        self.job_url = job_url
        self.github_url = github_url
        self.personal_writeup = personal_writeup
        self.output_dir = Path(output_dir)
        self.config_dir = config_dir
        self.model = model
        self.output_dir.mkdir(parents=True, exist_ok=True)

    @agent
    def researcher(self) -> Agent:
        """
        The researcher agent.
        """
        search_tool = SerperDevTool(api_key=SERPER_API_KEY)
        scrape_tool = ScrapeWebsiteTool()
        return Agent(
            config=self.agents_config["researcher"],
            tools=[search_tool, scrape_tool],
            llm=self.model,
            verbose=True,
        )

    @agent
    def profiler(self) -> Agent:
        """
        The profiler agent.
        """
        search_tool = SerperDevTool(api_key=SERPER_API_KEY)
        scrape_tool = ScrapeWebsiteTool()
        read_resume = FileReadTool(file_path=self.resume_path)
        semantic_search = MDXSearchTool(mdx=self.resume_path)
        return Agent(
            config=self.agents_config["profiler"],
            tools=[search_tool, scrape_tool, read_resume, semantic_search],
            llm=self.model,
            verbose=True,
        )

    @agent
    def resume_strategist(self) -> Agent:
        """
        The resume strategist agent.
        """
        search_tool = SerperDevTool(api_key=SERPER_API_KEY)
        scrape_tool = ScrapeWebsiteTool()
        read_resume = FileReadTool(file_path=self.resume_path)
        semantic_search = MDXSearchTool(mdx=self.resume_path)
        return Agent(
            config=self.agents_config["resume_strategist"],
            tools=[search_tool, scrape_tool, read_resume, semantic_search],
            llm=self.model,
            verbose=True,
        )

    @agent
    def interview_preparer(self) -> Agent:
        """
        The interview preparer agent.
        """
        search_tool = SerperDevTool(api_key=SERPER_API_KEY)
        scrape_tool = ScrapeWebsiteTool()
        read_resume = FileReadTool(file_path=self.resume_path)
        semantic_search = MDXSearchTool(mdx=self.resume_path)
        return Agent(
            config=self.agents_config["interview_preparer"],
            tools=[search_tool, scrape_tool, read_resume, semantic_search],
            llm=self.model,
            verbose=True,
        )

    @task
    def research_task(self) -> Task:
        """
        The research task.
        """
        return Task(
            config=self.tasks_config["research_task"],
        )

    @task
    def profile_task(self) -> Task:
        """
        The profile task.
        """
        return Task(
            config=self.tasks_config["profile_task"],
        )

    @task
    def resume_strategy_task(self) -> Task:
        """
        The resume strategy task.
        """
        return Task(
            config=self.tasks_config["resume_strategy_task"],
            output_file=str(self.output_dir / "tailored_resume.md"),
        )

    @task
    def interview_preparation_task(self) -> Task:
        """
        The interview preparation task.
        """
        return Task(
            config=self.tasks_config["interview_preparation_task"],
            output_file=str(self.output_dir / "interview_materials.md"),
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Job Application Crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
