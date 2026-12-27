# job-application-md-crewai

![Prepare application documents for review. Source material, crewai tasks, drafts.](workflow.svg)

With [uv](https://docs.astral.sh/uv/) and Make, run these commands from the repository root. Python 3.14 is the default.

```sh
make setup
make test
```

A project demonstrating how to use [CrewAI](https://github.com/joaomdmoura/crewAI) to orchestrate collaborative AI agents for tailoring your resume and preparing for job interviews. The project uses [uv](https://github.com/astral-sh/uv) for fast Python dependency management and virtual environments.

## Overview

**job-application-md-crewai** coordinates specialized AI agents to analyze job postings, review your resume and GitHub profile, generate a tailored resume, and create interview preparation materials. It leverages CrewAI for agent orchestration and supports easy configuration of agent behaviors and tasks.

- **CrewAI**: A framework for building and running collaborative, tool-using AI agents in Python.
- **uv**: A fast Python package and project manager, replacing pip and poetry for dependency management and virtual environments.

## Features

- Analyze job postings to extract key requirements
- Review your resume and GitHub profile for relevant experience
- Generate a customized resume aligned with the job description
- Create interview preparation materials with potential questions and talking points
- Simple, functional Python codebase

## Quick Start

1. **Install dependencies** (requires Python >=3.12):

   ```sh
   uv sync
   ```

2. **Configure environment variables**:

   Copy `.env-example` to `.env` and add your API keys:

   ```sh
   cp .env-example .env
   # Edit .env and provide your OpenAI and SerperDev API keys
   ```

   The `.env` file should look like:

   ```env
   OPENAI_API_KEY=YOUR_OPENAI_API_KEY
   SERPERDEV_API_KEY=YOUR_SERPERDEV_API_KEY
   ```

3. **Run the main script**:

   ```sh
   python job_application_crew.py --resume your_resume.md --job-url "https://example.com/job" --github-url "https://github.com/yourusername" --personal-writeup "Brief description about yourself"
   ```

   Optional arguments:

   - `--output-dir`: Directory to save output files (default: "output")
   - `--config-dir`: Directory containing configuration files (default: "config")
   - `--model`: LLM model to use (default: "gpt-4o-mini")

## Project Structure

- `job_application_crew.py` – Main script; coordinates the agent workflow for job application tasks
- `main.py` – (Entry point for custom workflows or development)
- `config/` – Configuration files for agents (`agents.yaml`) and tasks (`tasks.yaml`)
- `.env-example` – Example environment file (requires your API keys)
- `pyproject.toml` – Project dependencies and metadata

## Agents & Tasks

- **Agents**: Defined in `config/agents.yaml`, each agent specializes in a part of the job application process (e.g., resume analysis, job posting analysis, interview prep).
- **Tasks**: Defined in `config/tasks.yaml`, specifying the workflow and responsibilities for each agent.

## Output

The tool generates two files in the output directory:

- `tailored_resume.md`: A customized resume aligned with the job requirements
- `interview_materials.md`: Preparation materials for your interview

## Pre-commit Hooks

This project uses [pre-commit](https://pre-commit.com/) for code quality. To set up hooks, run:

```sh
uv run pre-commit install
```

## References

- [CrewAI Documentation](https://github.com/joaomdmoura/crewAI)
- [uv Documentation](https://github.com/astral-sh/uv)
