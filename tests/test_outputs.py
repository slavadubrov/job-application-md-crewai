from unittest.mock import patch


def test_task_paths_follow_output_dir(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("CREWAI_DISABLE_TELEMETRY", "true")
    monkeypatch.setenv("OTEL_SDK_DISABLED", "true")
    monkeypatch.setenv("PYTHON_DOTENV_DISABLED", "1")
    from job_application_crew import JobApplicationCrew

    output = tmp_path / "nested" / "results"
    with (
        patch.object(JobApplicationCrew, "map_all_task_variables", lambda self: None),
        patch("job_application_crew.Task") as task,
    ):
        crew = JobApplicationCrew("resume", "url", "profile", "text", output_dir=output)
        crew.resume_strategy_task()
        crew.interview_preparation_task()
    assert output.is_dir()
    assert [call.kwargs["output_file"] for call in task.call_args_list] == [
        str(output / "tailored_resume.md"),
        str(output / "interview_materials.md"),
    ]
