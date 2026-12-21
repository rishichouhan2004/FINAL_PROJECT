from service.auth_service import register_user, login_user, login_builder, login_admin

def registration():
    print("\n===== URBANPLOT REGISTRATION =====")
    full_name = input("Enter Full Name: ")
    email = input("Enter Email: ")
    password = input("Enter Password: ")
    phone = input("Enter Phone: ")
    address = input("Enter Address: ")
    print("\n1. Admin")
    print("2. Builder")
    print("3. Customer")
    choice = input("Select Role: ")
    if choice == "1":
        role = "Admin"
    elif choice == "2":
        role = "Builder"
    elif choice == "3":
        role = "Customer"
    else:
        print("Invalid Choice")
        return
    company_name = ""
    if role == "Builder":
        company_name = input("Enter Company Name: ")
    result = register_user(
        full_name,
        email,
        password,
        phone,
        address,
        role,
        company_name
    )
    if isinstance(result, int):
        print("Registration Successful!")
        print("Your User ID:", result)
    else:
        print(result)


def customer_login():
    print("\n===== CUSTOMER LOGIN =====")
    email = input("Enter Email: ")
    password = input("Enter Password: ")
    result = login_user(email, password)
    if isinstance(result, dict):
        print("\nLogin Successful!")
        print("Welcome,", result["full_name"])
        print("Customer ID:", result["user_id"])
        return result
    else:
        print(result)
        return None


def builder_login():
    print("\n===== BUILDER LOGIN =====")
    email = input("Enter Email: ")
    password = input("Enter Password: ")
    result = login_builder(email, password)

    if isinstance(result, dict):
        print("\nLogin Successful!")
        print("Welcome,", result["full_name"])
        print("Builder ID:", result["user_id"])
        return result

    else:
        print(result)
        return None


def admin_login():
    print("\n========== ADMIN LOGIN ==========")
    email = input("Enter Admin Email: ")
    password = input("Enter Admin Password: ")
    result = login_admin(email, password)
    if isinstance(result, dict):
        print("\nAdmin Login Successful!")
        print("Welcome,", result["full_name"])
        return result
    else:
        print("\n", result)
        return None
