from dao.payment_dao import get_approved_bookings, add_payment
from dao.payment_dao import get_total_paid_amount
def fetch_approved_bookings(customer_id):
    return get_approved_bookings(customer_id)



def create_payment(customer_id, booking_id, payment_amount, payment_method):
    bookings = get_approved_bookings(customer_id)
    selected_booking = None
    for booking in bookings:
        if booking["booking_id"] == booking_id:
            selected_booking = booking
            break
    if selected_booking is None:
        return "Approved Booking Not Found!"
    if payment_amount <= 0:
        return "Payment Amount Must Be Greater Than Zero!"
    total_paid = get_total_paid_amount(booking_id)
    remaining_amount = float(selected_booking["booking_amount"]) - total_paid
    if remaining_amount <= 0:
        return "Booking Amount Already Paid!"
    if payment_amount > remaining_amount:
        return f"Payment Exceeds Remaining Amount! Remaining: {remaining_amount}"
    if payment_method not in ["Cash", "UPI", "Bank Transfer", "Card"]:
        return "Invalid Payment Method!"
    payment_id = add_payment(
        booking_id,
        payment_amount,
        payment_method
    )
    return payment_id