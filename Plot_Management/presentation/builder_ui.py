from service.project_service import create_project, fetch_builder_projects
from service.property_service import create_property, create_builder_property, fetch_builder_properties

def create_project_ui(user):
    print("\n========== CREATE NEW PROJECT ==========")
    project_name = input("Enter Project Name: ")
    location = input("Enter Project Location: ")
    description = input("Enter Project Description: ")
    print("\n1. Ongoing")
    print("2. Completed")
    choice = input("Select Project Status: ")
    if choice == "1":
        project_status = "Ongoing"
    elif choice == "2":
        project_status = "Completed"
    else:
        print("Invalid Project Status!")
        return
    result = create_project(
        user["user_id"],
        project_name,
        location,
        description,
        project_status
    )
    if isinstance(result, int):
        print("\nProject Created Successfully!")
        print("Project ID:", result)
    else:
        print(result)

def view_my_projects_ui(user):
    print("\n========== MY PROJECTS ==========")
    result = fetch_builder_projects(user["user_id"])
    if isinstance(result, str):
        print(result)
        return
    for project in result:
        print("\nProject ID:", project["project_id"])
        print("Project Name:", project["project_name"])
        print("Location:", project["location"])
        print("Description:", project["description"])
        print("Status:", project["project_status"])
        print("Created At:", project["created_at"])
        print("--------------------------------")


def builder_dashboard(user):
    while True:
        print("\n========== BUILDER DASHBOARD ==========")
        print("Welcome,", user["full_name"])

        print("\n1. Create New Project")
        print("2. View My Projects")
        print("3. Add New Property")
        print("4. View My Properties")
        print("5. logout")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            create_project_ui(user)
        elif choice == "2":
            view_my_projects_ui(user)
        elif choice == "3":
            create_property_ui(user)
        elif choice == "4":
            view_my_properties_ui(user)
        elif choice == "5":
            print("Builder looged out successfully!")
            break
        else:
            print("Invalid Choice! Try Again.")



def create_property_ui(user):
    print("\n========== ADD NEW PROPERTY ==========")
    projects = fetch_builder_projects(user["user_id"])
    if isinstance(projects, str):
        print(projects)
        return
    print("\n========== YOUR PROJECTS ==========")
    for project in projects:
        print("Project ID:", project["project_id"])
        print("Project Name:", project["project_name"])
        print("Location:", project["location"])
        print("--------------------------------")
    try:
        project_id = int(input("\nEnter Project ID: "))
    except ValueError:
        print("Invalid Project ID!")
        return
    print("\n1. Flat")
    print("2. Plot")
    print("3. Shop")
    choice = input("Select Property Type: ")
    if choice == "1":
        property_type = "Flat"
    elif choice == "2":
        property_type = "Plot"
    elif choice == "3":
        property_type = "Shop"
    else:
        print("Invalid Property Type!")
        return
    property_number = input("Enter Property Number: ")
    try:
        price = float(input("Enter Property Price: "))
        area_sqft = float(input("Enter Area in Sqft: "))
    except ValueError:
        print("Please Enter Valid Numeric Values!")
        return
    result = create_builder_property(
        user["user_id"],
        project_id,
        property_type,
        property_number,
        price,
        area_sqft
    )
    if isinstance(result, int):
        print("\nProperty Added Successfully!")
        print("Property ID:", result)
    else:
        print(result)


def view_my_properties_ui(user):
    print("\n========== MY PROPERTIES ==========")
    result = fetch_builder_properties(user["user_id"])
    if isinstance(result, str):
        print(result)
        return
    for prop in result:
        print("\nProperty ID:", prop["property_id"])
        print("Project Name:", prop["project_name"])
        print("Property Type:", prop["property_type"])
        print("Property Number:", prop["property_number"])
        print("Price: ₹", prop["price"])
        print("Area:", prop["area_sqft"], "sqft")
        print("Status:", prop["property_status"])
        print("--------------------------------")
