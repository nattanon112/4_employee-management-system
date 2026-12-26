from app.storage import load_employees, save_employees
from app.validators import (
    validate_employee_id,
    validate_required_text,
)


def add_employee(
    employee_id,
    name,
    department,
    position,
    phone
):
    """
    Add a new employee.
    """

    employees = load_employees()

    employee_id = validate_employee_id(employee_id)

    # Check duplicate Employee ID
    for employee in employees:

        if employee["id"] == employee_id:

            raise ValueError("Employee ID already exists.")

    employee = {

        "id": employee_id,

        "name": validate_required_text(name, "Name"),

        "department": validate_required_text(
            department,
            "Department"
        ),

        "position": validate_required_text(
            position,
            "Position"
        ),

        "phone": validate_required_text(
            phone,
            "Phone"
        )
    }

    employees.append(employee)

    save_employees(employees)

    return employee


def get_all_employees():

    return load_employees()


def find_employee(employee_id):

    employees = load_employees()

    employee_id = validate_employee_id(employee_id)

    for employee in employees:

        if employee["id"] == employee_id:

            return employee

    return None


def update_employee(employee_id, updates):
    """
    Update existing employee.
    """

    employees = load_employees()

    employee_id = validate_employee_id(employee_id)

    allowed_fields = {

        "name",
        "department",
        "position",
        "phone"
    }

    if not updates:
        raise ValueError("No update data provided.")

    for field, value in updates.items():

        if field not in allowed_fields:

            raise ValueError(f"Invalid field: {field}")

        validate_required_text(value, field)

    for employee in employees:

        if employee["id"] == employee_id:

            employee.update({

                field: value.strip()

                for field, value in updates.items()

            })

            save_employees(employees)

            return employee

    raise ValueError("Employee not found.")


def delete_employee(employee_id):
    """
    Delete an employee.
    """

    employees = load_employees()

    employee_id = validate_employee_id(employee_id)

    for employee in employees:

        if employee["id"] == employee_id:

            employees.remove(employee)

            save_employees(employees)

            return employee

    raise ValueError("Employee not found.")