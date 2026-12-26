def validate_employee_id(employee_id):
    """
    Validate Employee ID.
    """

    if not employee_id or not employee_id.strip():
        raise ValueError("Employee ID cannot be empty.")

    return employee_id.strip().upper()


def validate_required_text(value, field_name):
    """
    Validate required text fields.
    """

    if not value or not value.strip():
        raise ValueError(f"{field_name} cannot be empty.")

    return value.strip()