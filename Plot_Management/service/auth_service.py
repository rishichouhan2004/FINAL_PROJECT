from dao.user_dao import add_user, get_user_by_email

def register_user(full_name, email, password, phone, address, role, company_name):
    if full_name == "" or email == "" or password == "":
        return "Required fields cannot be empty"
    if role not in ["Admin", "Builder", "Customer"]:
        return "Invalid user role"
    if role == "Builder" and company_name == "":
        return "Company name is required for Builder"
    user_id = add_user(
        full_name,
        email,
        password,
        phone,
        address,
        role,
        company_name
    )
    return user_id

def login_user(email, password):
    user = get_user_by_email(email)
    if user is None:
        return "Email not registered"
    if user["password"] != password:
        return "Incorrect password"
    if user["role"] != "Customer":
        return "This login is for customers only"
    return user


def login_builder(email, password):
    user = get_user_by_email(email)
    if user is None:
        return "Email not registered"
    if user["password"] != password:
        return "Incorrect password"
    if user["role"] != "Builder":
        return "This login is for builders only"
    return user



def login_admin(email, password):
    user = get_user_by_email(email)
    if user is None:
        return "Email not registered"
    if user["password"] != password:
        return "Incorrect password"
    if user["role"] != "Admin":
        return "This login is for Admin only"
    return user
