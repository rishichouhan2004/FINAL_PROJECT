from dao.project_dao import add_project, get_builder_projects
def create_project(builder_id, project_name, location, description, project_status):
    if project_name == "":
        return "Project name cannot be empty"
    if location == "":
        return "Project location cannot be empty"

    if project_status not in ["Ongoing", "Completed"]:
        return "Invalid project status"
    project_id = add_project(
        builder_id,
        project_name,
        location,
        description,
        project_status
    )
    return project_id

def fetch_builder_projects(builder_id):
    projects = get_builder_projects(builder_id)
    if not projects:
        return "No Projects Found!"
    return projects