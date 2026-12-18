import json
import tempfile
import unittest
from pathlib import Path

from app import main, store


class TaskCompletionPersistenceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "tasks.json"
        self.original_data_file = store.DATA_FILE
        store.DATA_FILE = self.data_file
        self.data_file.write_text(
            json.dumps(
                [
                    {
                        "id": 1,
                        "title": "Persist completion",
                        "description": "Regression fixture",
                        "status": "open",
                        "priority": "medium",
                        "created_at": "2026-01-01T00:00:00+00:00",
                        "completed_at": None,
                    }
                ]
            ),
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        store.DATA_FILE = self.original_data_file
        self.temp_dir.cleanup()

    def test_complete_endpoint_persists_task(self) -> None:
        completed_task = main.complete_existing_task(1)
        reloaded_task = main.read_task(1)

        self.assertEqual(completed_task["status"], "done")
        self.assertIsNotNone(completed_task["completed_at"])
        self.assertEqual(reloaded_task["status"], "done")
        self.assertIsNotNone(reloaded_task["completed_at"])
