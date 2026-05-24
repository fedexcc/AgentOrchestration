from src.sdk.decorators import task


def test_task_metadata_attached_to_wrapper_for_introspection():
    class ExampleAgent:
        @task(name="process_item", retries=2, timeout=15)
        async def process(self):
            return "ok"

    config = getattr(ExampleAgent.process, "__task_config__", None)
    assert config == {"name": "process_item", "retries": 2, "timeout": 15}
