class Project:
    def __init__(
        self,
        project_id=None,
        builder_id=None,
        project_name=None,
        location=None,
        description=None,
        project_status=None,
        created_at=None
    ):
        self.project_id = project_id
        self.builder_id = builder_id
        self.project_name = project_name
        self.location = location
        self.description = description
        self.project_status = project_status
        self.created_at = created_at