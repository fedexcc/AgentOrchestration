import tempfile
from pathlib import Path

import pytest

from src.agent.sandbox import AgentSandbox


def test_create_accepts_safe_agent_id():
    with tempfile.TemporaryDirectory() as tmp:
        sandbox = AgentSandbox(base_path=tmp)
        path = sandbox.create("agent-01.worker")
        assert path == Path(tmp).resolve() / "agent-01.worker"
        assert path.exists()


@pytest.mark.parametrize(
    "agent_id",
    [
        "../escape",
        "..\\escape",
        "nested/path",
        "nested\\path",
        "",
        " space",
        "bad$id",
    ],
)
def test_create_rejects_unsafe_agent_id(agent_id):
    with tempfile.TemporaryDirectory() as tmp:
        sandbox = AgentSandbox(base_path=tmp)
        with pytest.raises(ValueError, match="invalid agent_id|escapes"):
            sandbox.create(agent_id)
