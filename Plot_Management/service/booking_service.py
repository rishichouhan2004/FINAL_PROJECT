from dao.booking_dao import get_property_by_id, add_booking, get_customer_bookings, get_customer_payment_history
from dao.booking_dao import get_all_bookings
from dao.booking_dao import get_pending_bookings
from dao.booking_dao import update_booking_status
from dao.booking_dao import get_dashboard_summary

def create_booking(customer_id, property_id, booking_amount):
    property_data = get_property_by_id(property_id)
    if property_data is None:
        return "Property does not exist"
    if property_data["property_status"] != "Available":
        return "Property is not available"
    if booking_amount <= 0:
        return "Booking amount must be greater than zero"
    if booking_amount > property_data["price"]:
        return "Booking amount cannot exceed property price"
    booking_id = add_booking(
        customer_id,
        property_id,
        booking_amount
    )
    if booking_id is None:
        return "Property is no longer available"
    return booking_id


def fetch_customer_bookings(customer_id):
    bookings = get_customer_bookings(customer_id)
    return bookings


def fetch_customer_payment_history(customer_id):
    payments = get_customer_payment_history(customer_id)
    return payments

def fetch_all_bookings():
    bookings = get_all_bookings()
    return bookings

def fetch_pending_bookings():
    bookings = get_pending_bookings()
    return bookings

def manage_booking(booking_id, action):
    if action not in ["Approve", "Reject"]:
        return "Invalid Action!"
    result = update_booking_status(booking_id, action)
    if result:
        return f"Booking {action}d Successfully!"
    return "Booking Not Found or Already Processed!"

def fetch_dashboard_summary():
    summary = get_dashboard_summary()
    return summary