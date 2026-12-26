import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app import employee_service


class TestEmployeeService(unittest.TestCase):

    def setUp(self):

        # Create temporary directory
        self.temp_dir = tempfile.TemporaryDirectory()

        self.test_file = (
            Path(self.temp_dir.name) / "employees.json"
        )

        # Keep original functions before patching
        self.original_load_employees = (
            employee_service.load_employees
        )

        self.original_save_employees = (
            employee_service.save_employees
        )

        # Patch load_employees
        self.load_patcher = patch(
            "app.employee_service.load_employees",
            wraps=lambda *args, **kwargs:
                self.original_load_employees(
                    self.test_file
                )
        )

        self.load_patcher.start()

        # Patch save_employees
        self.save_patcher = patch(
            "app.employee_service.save_employees",
            wraps=lambda employees, *args, **kwargs:
                self.original_save_employees(
                    employees,
                    self.test_file
                )
        )

        self.save_patcher.start()

    def tearDown(self):

        self.load_patcher.stop()
        self.save_patcher.stop()

        self.temp_dir.cleanup()

    def test_add_employee(self):

        employee = employee_service.add_employee(
            "EMP001",
            "John Smith",
            "Engineering",
            "Developer",
            "0812345678"
        )

        self.assertEqual(employee["id"], "EMP001")
        self.assertEqual(employee["name"], "John Smith")

    def test_duplicate_employee(self):

        employee_service.add_employee(
            "EMP001",
            "John Smith",
            "Engineering",
            "Developer",
            "0812345678"
        )

        with self.assertRaises(ValueError):

            employee_service.add_employee(
                "EMP001",
                "David Brown",
                "IT",
                "Engineer",
                "0899999999"
            )

    def test_find_employee(self):

        employee_service.add_employee(
            "EMP001",
            "John Smith",
            "Engineering",
            "Developer",
            "0812345678"
        )

        employee = employee_service.find_employee("EMP001")

        self.assertIsNotNone(employee)

    def test_update_employee(self):

        employee_service.add_employee(
            "EMP001",
            "John Smith",
            "Engineering",
            "Developer",
            "0812345678"
        )

        updated = employee_service.update_employee(
            "EMP001",
            {"name": "John Brown"}
        )

        self.assertEqual(updated["name"], "John Brown")

    def test_delete_employee(self):

        employee_service.add_employee(
            "EMP001",
            "John Smith",
            "Engineering",
            "Developer",
            "0812345678"
        )

        employee_service.delete_employee("EMP001")

        employee = employee_service.find_employee("EMP001")

        self.assertIsNone(employee)

    def test_invalid_empty_name(self):

        with self.assertRaises(ValueError):

            employee_service.add_employee(
                "EMP001",
                "",
                "Engineering",
                "Developer",
                "0812345678"
            )


if __name__ == "__main__":

    unittest.main()
