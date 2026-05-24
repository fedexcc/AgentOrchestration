from pathlib import Path

from src.cli.main import cli


def test_cli_returns_error_without_command():
    code = cli([])
    assert code == 1


def test_deploy_returns_error_when_manifest_missing():
    code = cli(["deploy", "/tmp/does-not-exist.yaml"])
    assert code == 2


def test_deploy_returns_success_when_manifest_exists(tmp_path: Path):
    manifest = tmp_path / "agent.yaml"
    manifest.write_text("name: demo-agent\n")
    code = cli(["deploy", str(manifest)])
    assert code == 0
