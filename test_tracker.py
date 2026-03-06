import unittest
import os
import json
from task_tracker import add_task, load_tasks, save_tasks, complete_task, delete_task, list_tasks, search_tasks, generate_id, authenticate, assign_task
from utils import validate_email, calculate_completion_percentage, flatten, slugify, build_query, truncate


class TestTaskTracker(unittest.TestCase):
    def setUp(self):
        # clean up before each test
        if os.path.exists("tasks.json"):
            os.remove("tasks.json")

    def test_add_task(self):
        add_task("Write tests", "high", "connor")
        tasks = load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["title"], "Write tests")

    def test_add_duplicate_task(self):
        add_task("Write tests", "high")
        add_task("Write tests", "high")
        tasks = load_tasks()
        self.assertEqual(len(tasks), 1)

    def test_complete_task(self):
        add_task("Write tests", "high")
        tasks = load_tasks()
        task_id = tasks[0]["id"]
        complete_task(task_id)
        tasks = load_tasks()
        self.assertEqual(tasks[0]["status"], "done")

    def test_delete_task(self):
        add_task("Delete me", "low")
        tasks = load_tasks()
        task_id = tasks[0]["id"]
        delete_task(task_id)
        tasks = load_tasks()
        self.assertEqual(len(tasks), 0)

    def test_search_tasks(self):
        add_task("Fix login bug", "high")
        add_task("Update readme", "low")
        results = search_tasks("login")
        self.assertEqual(len(results), 1)

    def test_authenticate_success(self):
        self.assertTrue(authenticate("admin123"))

    def test_authenticate_failure(self):
        self.assertFalse(authenticate("wrong"))

    def test_assign_task(self):
        add_task("Assign me", "medium")
        tasks = load_tasks()
        task_id = tasks[0]["id"]
        assign_task(task_id, "connor")
        tasks = load_tasks()
        self.assertEqual(tasks[0]["assigned_to"], "connor")


class TestUtils(unittest.TestCase):
    def test_validate_email_valid(self):
        self.assertTrue(validate_email("test@example.com"))

    def test_validate_email_invalid(self):
        self.assertFalse(validate_email("notanemail"))

    def test_calculate_completion(self):
        self.assertEqual(calculate_completion_percentage(5, 10), 50.0)

    def test_calculate_completion_zero(self):
        self.assertEqual(calculate_completion_percentage(0, 0), 0)

    def test_flatten(self):
        self.assertEqual(flatten([1, [2, 3], 4]), [1, 2, 3, 4])

    def test_slugify(self):
        self.assertEqual(slugify("Hello World!"), "hello-world-")

    def test_build_query(self):
        query = build_query("tasks", {"status": "done", "priority": "high"})
        self.assertIn("SELECT * FROM tasks", query)

    def test_truncate(self):
        self.assertEqual(truncate("short"), "short")
        self.assertEqual(len(truncate("a" * 100)), 53)


if __name__ == "__main__":
    unittest.main()
