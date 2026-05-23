from pathlib import Path

from src.cli import main


def test_cli_expands_user_config_path(monkeypatch, tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    cfg = home / "cfg.json"
    cfg.write_text("{}")

    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setattr("sys.argv", ["ao", "--config", "~/cfg.json", "init", "demo"])

    captured = {}

    def fake_config(path=None):
        captured["path"] = path
        return object()

    monkeypatch.setattr(main, "Config", fake_config)
    main.cli()

    assert captured["path"] == str(cfg.resolve())


def test_cli_resolves_relative_config_path(monkeypatch, tmp_path):
    cfg = tmp_path / "config.json"
    cfg.write_text("{}")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.argv", ["ao", "--config", "./config.json", "status"])

    captured = {}

    def fake_config(path=None):
        captured["path"] = path
        return object()

    monkeypatch.setattr(main, "Config", fake_config)
    main.cli()

    assert captured["path"] == str(cfg.resolve())
