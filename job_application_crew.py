"""Four crewAI agents. Two read web pages, two write one file each."""

import os

from crewai import LLM, Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.tools import BaseTool
from crewai_tools import ScrapeWebsiteTool, SerperDevTool

DEFAULT_MODEL = "gpt-6-luna"


def web_tools() -> list[BaseTool]:
    """A page reader, and Google search if there is a key for it."""
    tools: list[BaseTool] = [ScrapeWebsiteTool()]
    if os.getenv("SERPER_API_KEY"):
        tools.append(SerperDevTool())
    return tools


@CrewBase
class JobApplicationCrew:
    """The prompts are in config/. The tasks run in the order of the methods below."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self, model: str = DEFAULT_MODEL) -> None:
        self.model = model

    # These two read pages that other people write. Their prompts do not contain the resume.
    @agent
    def researcher(self) -> Agent:
        return self._agent("researcher", web_tools())

    @agent
    def profiler(self) -> Agent:
        return self._agent("profiler", web_tools())

    # These two have no tools: everything they need is in the prompt.
    @agent
    def resume_strategist(self) -> Agent:
        return self._agent("resume_strategist", [])

    @agent
    def interview_preparer(self) -> Agent:
        return self._agent("interview_preparer", [])

    def _agent(self, name: str, tools: list[BaseTool]) -> Agent:
        return Agent(
            config=self.agents_config[name], tools=tools, llm=LLM(model=self.model)
        )

    @task
    def research_task(self) -> Task:
        return Task(config=self.tasks_config["research_task"])

    @task
    def profile_task(self) -> Task:
        return Task(config=self.tasks_config["profile_task"])

    @task
    def resume_strategy_task(self) -> Task:
        return Task(config=self.tasks_config["resume_strategy_task"])

    @task
    def interview_preparation_task(self) -> Task:
        return Task(config=self.tasks_config["interview_preparation_task"])

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
