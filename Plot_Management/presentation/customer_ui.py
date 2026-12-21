from service.property_service import fetch_available_properties
from service.site_visit_service import fetch_customer_site_visits
from service.booking_service import create_booking
from service.booking_service import create_booking, fetch_customer_bookings
from service.booking_service import create_booking, fetch_customer_bookings, fetch_customer_payment_history
from service.review_service import create_review
from service.payment_service import fetch_approved_bookings, create_payment
def view_available_properties():
    print("\n========== AVAILABLE PROPERTIES ==========")
    properties = fetch_available_properties()
    if not properties:
        print("No Available Properties Found!")
        return
    for property in properties:
        print("\nProperty ID:", property["property_id"])
        print("Project Name:", property["project_name"])
        print("Location:", property["location"])
        print("Property Type:", property["property_type"])
        print("Property Number:", property["property_number"])
        print("Price: ₹", property["price"])
        print("Area:", property["area_sqft"], "Sqft")
        print("--------------------------------------")


def view_my_site_visits(user):
    print("\n========== MY SITE VISITS ==========")
    visits = fetch_customer_site_visits(user["user_id"])
    if not visits:
        print("No Site Visits Found!")
        return
    for visit in visits:
        print("\nVisit ID:", visit["visit_id"])
        print("Property Number:", visit["property_number"])
        print("Project Name:", visit["project_name"])
        print("Location:", visit["location"])
        print("Visit Date:", visit["visit_date"])
        print("Visit Status:", visit["visit_status"])
        print("Remarks:", visit["remarks"])
        print("--------------------------------------")


def view_my_bookings(user):
    print("\n========== MY BOOKINGS ==========")
    bookings = fetch_customer_bookings(user["user_id"])
    if not bookings:
        print("No Bookings Found!")
        return
    for booking in bookings:
        print("\nBooking ID:", booking["booking_id"])
        print("Project Name:", booking["project_name"])
        print("Location:", booking["location"])
        print("Property Number:", booking["property_number"])
        print("Property Type:", booking["property_type"])
        print("Property Price: ₹", booking["price"])
        print("Booking Date:", booking["booking_date"])
        print("Booking Amount: ₹", booking["booking_amount"])
        print("Booking Status:", booking["booking_status"])
        print("--------------------------------------")




def view_payment_history(user):
    print("\n========== PAYMENT HISTORY ==========")
    payments = fetch_customer_payment_history(user["user_id"])
    if not payments:
        print("No Payment Records Found!")
        return
    for payment in payments:
        print("\nPayment ID:", payment["payment_id"])
        print("Booking ID:", payment["booking_id"])
        print("Property Number:", payment["property_number"])
        print("Payment Amount: ₹", payment["payment_amount"])
        print("Payment Date:", payment["payment_date"])
        print("Payment Method:", payment["payment_method"])
        print("Payment Status:", payment["payment_status"])
        print("--------------------------------------")

def give_property_review(user):
    print("\n========== GIVE PROPERTY REVIEW ==========")
    property_id = input("Enter Property ID: ")
    if property_id == "":
        print("Property ID cannot be empty!")
        return
    if not property_id.isdigit():
        print("Property ID must be a number!")
        return
    property_id = int(property_id)
    rating = input("Enter Rating (1-5): ")
    if rating == "":
        print("Rating cannot be empty!")
        return
    if not rating.isdigit():
        print("Rating must be a number!")
        return
    rating = int(rating)
    comment = input("Enter Your Review: ")
    if comment == "":
        print("Review comment cannot be empty!")
        return
    result = create_review(
        user["user_id"],
        property_id,
        rating,
        comment
    )
    if isinstance(result, int):
        print("\nReview Submitted Successfully!")
        print("Your Review ID:", result)
    else:
        print("\n", result)



def book_property_ui(user):
    print("\n========== BOOK PROPERTY ==========")
    property_id = int(input("Enter Property ID: "))
    booking_amount = float(input("Enter Booking Amount: "))
    result = create_booking(
        user["user_id"],
        property_id,
        booking_amount
    )
    if isinstance(result, int):
        print("\nBooking Request Submitted Successfully!")
        print("Your Booking ID:", result)
        print("Booking Status: Pending")
    else:
        print("\n", result)


def customer_dashboard(user):
    while True:
        print("\n========== CUSTOMER DASHBOARD ==========")
        print("Welcome,", user["full_name"])
        print("\n1. View Available Properties")
        print("2. View My Site Visits")
        print("3. Book Property")
        print("4. View My Bookings")
        print("5. View Payment History")
        print("6. make payment")
        print("7. Give Property Review")
        print("8. Logout")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            view_available_properties()
        elif choice == "2":
            view_my_site_visits(user)

        elif choice == "3":
            book_property_ui(user)

        elif choice == "4":
            view_my_bookings(user)

        elif choice == "5":
            view_payment_history(user)

        elif choice == "6":
            make_payment_ui(user)

        elif choice =="7":
           give_property_review(user)

        elif choice == "8":
            print("Logged Out Successfully!")
            break

        else:
            print("Invalid Choice! Try Again.")

def make_payment_ui(user):
    print("\n========== MAKE PAYMENT ==========")
    bookings = fetch_approved_bookings(user["user_id"])
    if not bookings:
        print("\nNo Approved Bookings Found!")
        return
    for booking in bookings:
        print("\nBooking ID:", booking["booking_id"])
        print("Project Name:", booking["project_name"])
        print("Property Number:", booking["property_number"])
        print("Booking Amount:", booking["booking_amount"])
        print("--------------------------------")
    booking_id = input("\nEnter Booking ID: ")
    if not booking_id.isdigit():
        print("\nInvalid Booking ID!")
        return
    amount = input("Enter Payment Amount: ")
    try:
        payment_amount = float(amount)
    except ValueError:
        print("\nInvalid Payment Amount!")
        return
    print("\nSelect Payment Method")
    print("1. Cash")
    print("2. UPI")
    print("3. Bank Transfer")
    print("4. Card")
    method_choice = input("\nEnter Your Choice: ")
    methods = {
        "1": "Cash",
        "2": "UPI",
        "3": "Bank Transfer",
        "4": "Card"
    }
    if method_choice not in methods:
        print("\nInvalid Payment Method!")
        return
    result = create_payment(
        user["user_id"],
        int(booking_id),
        payment_amount,
        methods[method_choice]
    )
    if isinstance(result, int):
        print("\nDemo Payment Record Created Successfully!")
        print("Payment ID:", result)
    else:
        print("\n", result)