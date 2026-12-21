from presentation.auth_ui import registration, customer_login, builder_login, admin_login
from presentation.customer_ui import customer_dashboard
from presentation.builder_ui import builder_dashboard
from presentation.admin_ui import admin_dashboard
while True:
    print("1. Register")
    print("2. Customer Login")
    print("3. Builder Login")
    print("4. Admin Login")
    print("5. Exit")
    choice = input("\nEnter your choice: ")
    if choice == "1":
        registration()
    elif choice == "2":
        user = customer_login()
        if user:
            customer_dashboard(user)
    elif choice == "3":
        user = builder_login()
        if user:
            builder_dashboard(user)
    elif choice == "4":
            user = admin_login()

            if user:
                admin_dashboard(user)
                
    elif choice == "5":
        print("Thank you for visiting UrbanPlot!")
        break
    else:
        print("Invalid Choice! Try Again.")
