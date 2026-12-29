"""Write a resume and interview notes for one job posting."""

import argparse
from pathlib import Path

from dotenv import load_dotenv

from job_application_crew import DEFAULT_MODEL, JobApplicationCrew


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--resume", type=Path, required=True, help="your resume, a Markdown file"
    )
    parser.add_argument("--job-url", required=True, help="the page of the job posting")
    parser.add_argument(
        "--github-url", required=True, help="your GitHub profile or your own site"
    )
    parser.add_argument(
        "--personal-writeup",
        default="not given",
        help="a few sentences about you and what you are looking for",
    )
    parser.add_argument(
        "--output-dir", type=Path, default=Path("output"), help="default: %(default)s"
    )
    parser.add_argument("--model", default=DEFAULT_MODEL, help="default: %(default)s")
    args = parser.parse_args()
    if not args.resume.is_file():
        parser.error(f"there is no file {args.resume}")
    return args


def main() -> None:
    args = parse_args()
    load_dotenv()
    # Before the paid calls: a wrong path must not fail after them.
    resume = args.resume.read_text(encoding="utf-8")
    args.output_dir.mkdir(parents=True, exist_ok=True)

    result = (
        JobApplicationCrew(args.model)
        .crew()
        .kickoff(
            inputs={
                "job_posting_url": args.job_url,
                "github_url": args.github_url,
                "personal_writeup": args.personal_writeup,
                "resume": resume,
            }
        )
    )
    *_, new_resume, interview = result.tasks_output
    for name, output in (
        ("tailored_resume.md", new_resume),
        ("interview_materials.md", interview),
    ):
        path = args.output_dir / name
        path.write_text(output.raw.strip() + "\n", encoding="utf-8")
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
