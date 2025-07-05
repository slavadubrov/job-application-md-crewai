#!/usr/bin/env python

import os

from crewai.flow.flow import Flow, start
from dotenv import load_dotenv
from pydantic import BaseModel

from job_application_crew import JobApplicationCrew

load_dotenv()


class JobApplicationState(BaseModel):
    """
    The state of the job application flow.
    """

    id: str = ""
    resume_path: str = ""
    job_url: str = ""
    github_url: str = ""
    personal_writeup: str = ""
    output_dir: str = "docs"
    tailored_resume_path: str = ""
    interview_materials_path: str = ""


class JobApplicationFlow(Flow[JobApplicationState]):
    """
    The job application flow.
    """

    initial_state = JobApplicationState

    @start()
    def run_job_application_crew(self):
        """
        Run the Job Application Crew.
        """
        print("Starting Job Application Crew...")
        crew = JobApplicationCrew(
            resume_path=self.state.resume_path,
            job_url=self.state.job_url,
            github_url=self.state.github_url,
            personal_writeup=self.state.personal_writeup,
            output_dir=self.state.output_dir,
        )
        output = crew.crew().kickoff(
            inputs={
                "job_posting_url": self.state.job_url,
                "github_url": self.state.github_url,
                "personal_writeup": self.state.personal_writeup,
            }
        )
        tailored_resume_path = os.path.join(self.state.output_dir, "tailored_resume.md")
        interview_materials_path = os.path.join(
            self.state.output_dir, "interview_materials.md"
        )
        print(f"Tailored resume saved to: {tailored_resume_path}")
        print(f"Interview materials saved to: {interview_materials_path}")
        self.state.tailored_resume_path = tailored_resume_path
        self.state.interview_materials_path = interview_materials_path
        return output


def kickoff():
    """
    Kickoff the job application flow.
    """
    # You can set these values here or load from environment/CLI as needed
    resume_path = os.getenv("RESUME_PATH", "./docs/cv.md")
    job_url = os.getenv("JOB_URL", "https://rewire.recruitee.com/o/principal")
    github_url = os.getenv("GITHUB_URL", "https://github.com/slavadubrov")
    personal_writeup = os.getenv(
        "PERSONAL_WRITEUP",
        "A passionate AI engineer with 10 years of experience in the field. I am looking for a new challenge and a new opportunity to grow.",
    )
    output_dir = os.getenv("OUTPUT_DIR", "docs")

    flow = JobApplicationFlow()
    flow.state.resume_path = resume_path
    flow.state.job_url = job_url
    flow.state.github_url = github_url
    flow.state.personal_writeup = personal_writeup
    flow.state.output_dir = output_dir
    flow.kickoff()


def plot():
    """
    Plot the job application flow.
    """
    flow = JobApplicationFlow()
    flow.plot()


if __name__ == "__main__":
    kickoff()
