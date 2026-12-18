import json
import tempfile
import unittest
from pathlib import Path

from app import main, store
from app.schemas import TaskCreate


class TaskCreationPersistenceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "tasks.json"
        self.original_data_file = store.DATA_FILE
        store.DATA_FILE = self.data_file
        self.data_file.write_text("[]", encoding="utf-8")

    def tearDown(self) -> None:
        store.DATA_FILE = self.original_data_file
        self.temp_dir.cleanup()

    def test_created_task_is_retrievable_by_id(self) -> None:
        created_task = main.add_task(
            TaskCreate(
                title="Retrieve created task",
                description="Creation persistence regression fixture",
            )
        )

        reloaded_task = main.read_task(created_task["id"])

        self.assertEqual(reloaded_task["id"], created_task["id"])
        self.assertEqual(reloaded_task["title"], "Retrieve created task")
        self.assertEqual(reloaded_task["status"], "open")
