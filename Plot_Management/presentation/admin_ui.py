from service.booking_service import fetch_all_bookings
from service.booking_service import fetch_pending_bookings
from service.booking_service import manage_booking
from service.booking_service import fetch_dashboard_summary
def admin_dashboard(user):
    while True:
        print("\n========== ADMIN DASHBOARD ==========")
        print("Welcome,", user["full_name"])

        print("\n1. View All Bookings")
        print("2. Manage Bookings")
        print("3. View Dashboard Summary")
        print("4. Logout")

        choice = input("\nEnter your choice: ")
        if choice == "1":
            print("\n========== ALL BOOKINGS ==========")
            bookings = fetch_all_bookings()
            if not bookings:
                print("\nNo Bookings Found!")
            else:
                for booking in bookings:
                    print("\nBooking ID:", booking["booking_id"])
                    print("Customer Name:", booking["customer_name"])
                    print("Customer Email:", booking["customer_email"])
                    print("Project Name:", booking["project_name"])
                    print("Location:", booking["location"])
                    print("Property Type:", booking["property_type"])
                    print("Property Number:", booking["property_number"])
                    print("Property Price:", booking["property_price"])
                    print("Booking Amount:", booking["booking_amount"])
                    print("Booking Date:", booking["booking_date"])
                    print("Booking Status:", booking["booking_status"])
                    print("--------------------------------")


        elif choice == "2":
            print("\n========== PENDING BOOKINGS ==========")
            bookings = fetch_pending_bookings()
            if not bookings:
                print("\nNo Pending Bookings Found!")
            else:
                for booking in bookings:
                    print("\nBooking ID:", booking["booking_id"])
                    print("Customer Name:", booking["customer_name"])
                    print("Project Name:", booking["project_name"])
                    print("Property Type:", booking["property_type"])
                    print("Property Number:", booking["property_number"])
                    print("Booking Amount:", booking["booking_amount"])
                    print("Booking Date:", booking["booking_date"])
                    print("Booking Status:", booking["booking_status"])
                    print("--------------------------------")

                booking_id = input("\nEnter Booking ID to Manage: ")

                if not booking_id.isdigit():
                    print("\nInvalid Booking ID!")
                else:
                    print("\n1. Approve Booking")
                    print("2. Reject Booking")

                    action_choice = input("\nEnter Your Choice: ")

                    if action_choice == "1":
                        result = manage_booking(int(booking_id), "Approve")
                        print("\n", result)

                    elif action_choice == "2":
                        result = manage_booking(int(booking_id), "Reject")
                        print("\n", result)

                    else:
                        print("\nInvalid Choice!")

        elif choice == "3":
            print("\n========== URBANPLOT DASHBOARD SUMMARY ==========")
            summary = fetch_dashboard_summary()
            print("\nTotal Customers:", summary["total_customers"])
            print("Total Builders:", summary["total_builders"])
            print("Total Projects:", summary["total_projects"])
            print("Total Properties:", summary["total_properties"])

            print("\nTotal Bookings:", summary["total_bookings"])
            print("Pending Bookings:", summary["pending_bookings"])
            print("Approved Bookings:", summary["approved_bookings"])
            print("Rejected Bookings:", summary["rejected_bookings"])

            print("\n=================================================")                


        elif choice == "4":
            print("\nAdmin Logged Out Successfully!")
            break

        else:
            print("\nInvalid Choice! Try Again.")