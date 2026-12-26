from app.employee_service import (
    add_employee,
    get_all_employees,
    find_employee,
    update_employee,
    delete_employee
)


def display_menu():

    print("\n" + "=" * 45)

    print("       EMPLOYEE MANAGEMENT SYSTEM")

    print("=" * 45)

    print("1. Add Employee")

    print("2. View All Employees")

    print("3. Search Employee")

    print("4. Update Employee")

    print("5. Delete Employee")

    print("6. Exit")

    print("=" * 45)


def add_employee_menu():

    print("\n--- ADD EMPLOYEE ---")

    employee_id = input("Employee ID: ")

    name = input("Full Name: ")

    department = input("Department: ")

    position = input("Position: ")

    phone = input("Phone: ")

    employee = add_employee(
        employee_id,
        name,
        department,
        position,
        phone
    )

    print("\nEmployee added successfully!")

    print(employee)


def view_employees_menu():

    print("\n--- EMPLOYEE LIST ---")

    employees = get_all_employees()

    if not employees:

        print("No employees found.")

        return

    print(
        f"{'ID':<12}"
        f"{'NAME':<22}"
        f"{'DEPARTMENT':<18}"
    )

    print("-" * 52)

    for employee in employees:

        print(
            f"{employee['id']:<12}"
            f"{employee['name']:<22}"
            f"{employee['department']:<18}"
        )

    print(f"\nTotal Employees: {len(employees)}")


def search_employee_menu():

    print("\n--- SEARCH EMPLOYEE ---")

    employee_id = input("Enter Employee ID: ")

    employee = find_employee(employee_id)

    if employee is None:

        print("Employee not found.")

        return

    for key, value in employee.items():

        print(f"{key.title()}: {value}")


def update_employee_menu():

    print("\n--- UPDATE EMPLOYEE ---")

    employee_id = input("Enter Employee ID: ")

    employee = find_employee(employee_id)

    if employee is None:

        print("Employee not found.")

        return

    print("\nCurrent Information:")

    for key, value in employee.items():

        print(f"{key.title()}: {value}")

    print("\nEnter new information.")

    print("Leave blank to keep the current value.")

    updates = {}

    for field in [
        "name",
        "department",
        "position",
        "phone"
    ]:

        new_value = input(
            f"New {field.title()} "
            f"[{employee[field]}]: "
        )

        if new_value.strip():

            updates[field] = new_value

    if not updates:

        print("No changes made.")

        return

    updated_employee = update_employee(
        employee_id,
        updates
    )

    print("\nEmployee updated successfully!")

    print(updated_employee)


def delete_employee_menu():

    print("\n--- DELETE EMPLOYEE ---")

    employee_id = input("Enter Employee ID: ")

    employee = find_employee(employee_id)

    if employee is None:

        print("Employee not found.")

        return

    print(f"Employee: {employee['name']}")

    confirmation = input(
        "Are you sure? (y/n): "
    ).strip().lower()

    if confirmation == "y":

        delete_employee(employee_id)

        print("Employee deleted successfully!")

    else:

        print("Delete cancelled.")


def main():

    while True:

        try:

            display_menu()

            choice = input("Select Menu: ").strip()

            if choice == "1":

                add_employee_menu()

            elif choice == "2":

                view_employees_menu()

            elif choice == "3":

                search_employee_menu()

            elif choice == "4":

                update_employee_menu()

            elif choice == "5":

                delete_employee_menu()

            elif choice == "6":

                print("\nGoodbye!")

                break

            else:

                print("Invalid menu selection.")

        except (ValueError, OSError) as error:

            print(f"\nError: {error}")

        input("\nPress Enter to continue...")


if __name__ == "__main__":

    main()