# Job application crew

Four AI agents read a job posting, your GitHub profile and your resume. They write a new version of the resume for this job and a
list of questions for the first interview.

The agents and their prompts come from a lesson of the DeepLearning.AI course
[Multi AI Agent Systems with crewAI](https://www.deeplearning.ai/courses/multi-ai-agent-systems-with-crewai). This repository
turns the lesson into a command, gives the resume only to the agents that need it, and tests all four agents without a key.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/two-files.dark.svg">
  <img alt="Two agents read the job page and your profile at the same time; a third writes tailored_resume.md from their results and your resume; a fourth writes interview_materials.md; you compare the two resumes" src="docs/diagrams/two-files.svg" width="840">
</picture>

## Run it

You need [uv](https://docs.astral.sh/uv/), Make and an OpenAI API key. The calls cost money.

```bash
git clone https://github.com/slavadubrov/job-application-md-crewai
cd job-application-md-crewai
make setup
cp .env.example .env        # then put your key into .env
uv run main.py --resume resume.md \
  --job-url "https://example.com/job" \
  --github-url "https://github.com/you"
```

The results are `output/tailored_resume.md` and `output/interview_materials.md`. A second run replaces them.

| Option | Default | Meaning |
| --- | --- | --- |
| `--resume` | required | your resume, a Markdown file |
| `--job-url` | required | the page of the job posting |
| `--github-url` | required | your GitHub profile or your own site |
| `--personal-writeup` | not given | a few sentences about you and what you are looking for |
| `--output-dir` | `output` | the folder for both files |
| `--model` | `gpt-6-luna` | a model name that crewAI knows |

With a `SERPER_API_KEY` in `.env`, the first two agents can also search with Google. Without it, they only read pages.

## Before you send the resume

- **Compare it with the old one.** The prompt says "Don't make up any information", but no code checks the result.
- **Look at the log if the text is too general.** The page reader gets little or no text from a page that needs JavaScript. The
  agent may then write requirements that are not in the posting.
- **Know what leaves your computer.** Your resume goes to the model provider. The search words go to Serper if you set its key.

## Change it

| File | Contents |
| --- | --- |
| [`config/tasks.yaml`](config/tasks.yaml) | what each agent must do, and whose results it gets (`context`) |
| [`config/agents.yaml`](config/agents.yaml) | the role of each agent |
| [`job_application_crew.py`](job_application_crew.py) | which agent has which tools |
| [`main.py`](main.py) | the options and the two files |

## Development

`make check` runs Ruff, Pyrefly, Skylos and the tests. The tests run the whole command, and a small local server answers in place
of OpenAI. `make help` lists all targets. The project supports Python 3.12 and later; 3.14 is the default.

License: [MIT](LICENSE) for my code. The prompts in `config/` come from the course and belong to its authors.
