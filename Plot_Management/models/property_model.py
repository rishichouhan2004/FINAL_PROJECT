class Property:
    def __init__(
        self,
        property_id=None,
        project_id=None,
        property_type=None,
        property_number=None,
        price=None,
        area_sqft=None,
        property_status="Available"
    ):
        self.property_id = property_id
        self.project_id = project_id
        self.property_type = property_type
        self.property_number = property_number
        self.price = price
        self.area_sqft = area_sqft
        self.property_status = property_status