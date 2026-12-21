class User:
    def __init__(
        self,
        user_id=None,
        full_name=None,
        email=None,
        password=None,
        phone=None,
        address=None,
        role=None,
        company_name=None,
        created_at=None
    ):
        self.user_id = user_id
        self.full_name = full_name
        self.email = email
        self.password = password
        self.phone = phone
        self.address = address
        self.role = role
        self.company_name = company_name
        self.created_at = created_at