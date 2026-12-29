"""Run the command with a local server that answers like the OpenAI API."""

import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Barrier, Thread

import pytest

from main import main

ANSWERS = {
    "Tech Job Researcher": "REQUIREMENTS: Python",
    "Personal Profiler for Engineers": "PROFILE: maintains a web framework",
    "Resume Strategist for Engineers": "# Alex Example, new version",
    "Engineering Interview Preparer": "QUESTIONS: why Python?",
}
RESEARCHER, PROFILER, STRATEGIST, PREPARER = ANSWERS
RESUME = "# Alex Example\n\nBuilt {services} in Python for four years.\n"


@pytest.fixture
def requests(monkeypatch, tmp_path):
    """Requests by agent. The first two answers wait until both requests are there."""
    received = {}
    both_are_there = Barrier(2)

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            prompt = "\n".join(str(m["content"]) for m in request["messages"])
            (role,) = [role for role in ANSWERS if f"You are {role}" in prompt]
            received[role] = {"prompt": prompt, "tools": request.get("tools")}
            if role in (RESEARCHER, PROFILER):
                both_are_there.wait(timeout=20)
            message = {"role": "assistant", "content": ANSWERS[role]}
            choice = {"index": 0, "finish_reason": "stop", "message": message}
            body = {"id": "1", "object": "chat.completion", "created": 0, "model": "x"}
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(body | {"choices": [choice]}).encode())

        def log_message(self, format, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    Thread(target=server.serve_forever, daemon=True).start()
    for name, value in {
        "OPENAI_API_KEY": "not-a-key",
        "OPENAI_BASE_URL": f"http://127.0.0.1:{server.server_port}",
        "HOME": str(tmp_path),  # crewAI keeps its own files there
        "CREWAI_DISABLE_TELEMETRY": "true",
        "OTEL_SDK_DISABLED": "true",
        "PYTHON_DOTENV_DISABLED": "1",
    }.items():
        monkeypatch.setenv(name, value)
    yield received
    server.shutdown()
    server.server_close()


def run(monkeypatch, resume, output):
    options = {
        "--resume": resume,
        "--job-url": "https://example.com/job",
        "--github-url": "https://github.com/example",
        "--personal-writeup": "I like small teams.",
        "--output-dir": output,
    }
    argv = [str(part) for option in options.items() for part in option]
    monkeypatch.setattr(sys, "argv", ["main.py", *argv])
    main()


def test_four_agents_write_two_files(requests, monkeypatch, tmp_path):
    resume, output = tmp_path / "resume.md", tmp_path / "new" / "folder"
    resume.write_text(RESUME)
    run(monkeypatch, resume, output)

    assert (output / "tailored_resume.md").read_text() == ANSWERS[STRATEGIST] + "\n"
    assert (output / "interview_materials.md").read_text() == ANSWERS[PREPARER] + "\n"

    prompts = {role: request["prompt"] for role, request in requests.items()}
    assert "https://example.com/job" in prompts[RESEARCHER]
    assert "https://github.com/example" in prompts[PROFILER]
    assert "I like small teams." in prompts[PROFILER]
    # The agents that read web pages do not get the resume. The writer gets all of it.
    assert "four years" not in prompts[RESEARCHER] + prompts[PROFILER]
    assert "Built {services} in Python for four years." in prompts[STRATEGIST]
    assert ANSWERS[RESEARCHER] in prompts[STRATEGIST]
    assert ANSWERS[PROFILER] in prompts[STRATEGIST]
    assert ANSWERS[STRATEGIST] in prompts[PREPARER]
    # Only the first two can call tools.
    assert [role for role in ANSWERS if requests[role]["tools"]] == [
        RESEARCHER,
        PROFILER,
    ]


def test_a_missing_resume_stops_before_the_first_call(requests, monkeypatch, tmp_path):
    with pytest.raises(SystemExit) as stop:
        run(monkeypatch, tmp_path / "missing.md", tmp_path / "output")
    assert stop.value.code == 2
    assert requests == {}
