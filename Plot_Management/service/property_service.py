from dao.property_dao import add_property, get_available_properties, get_builder_properties
from dao.project_dao import get_builder_projects

def create_property(project_id, property_type, property_number, price, area_sqft):
    if property_type not in ["Flat", "Plot", "Shop"]:
        return "Invalid Property Type"
    if property_number == "":
        return "Property Number cannot be empty"
    if price <= 0:
        return "Price must be greater than zero"
    if area_sqft <= 0:
        return "Area must be greater than zero"
    property_id = add_property(
        project_id,
        property_type,
        property_number,
        price,
        area_sqft
    )
    return property_id

def fetch_available_properties():
    properties = get_available_properties()
    return properties



def create_builder_property(builder_id, project_id, property_type, property_number, price, area_sqft):
    projects = get_builder_projects(builder_id)
    project_found = False
    for project in projects:
        if project["project_id"] == project_id:
            project_found = True
            break
    if not project_found:
        return "You cannot add property to another Builder's project!"
    return create_property(
        project_id,
        property_type,
        property_number,
        price,
        area_sqft
    )


from dao.property_dao import get_builder_properties
def fetch_builder_properties(builder_id):
    properties = get_builder_properties(builder_id)
    if not properties:
        return "No Properties Found!"
    return properties
