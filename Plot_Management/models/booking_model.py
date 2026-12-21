class Booking:
    def __init__(
        self,
        booking_id=None,
        customer_id=None,
        property_id=None,
        booking_date=None,
        booking_amount=None,
        booking_status="Pending"
    ):
        self.booking_id = booking_id
        self.customer_id = customer_id
        self.property_id = property_id
        self.booking_date = booking_date
        self.booking_amount = booking_amount
        self.booking_status = booking_status