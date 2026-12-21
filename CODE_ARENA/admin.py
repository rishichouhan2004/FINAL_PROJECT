import json
import os
from rich.console import Console
from rich.panel import Panel
from menu import display_menu
console = Console()
def create_admin():
    console.print(
        Panel(
            "[bold cyan]CREATE ADMIN ACCOUNT[/bold cyan]",
            title="🔐 FOODFLOW",
            width=50
        )
    )
    admin_id = input("Enter Admin ID: ")
    password = input("Enter Admin Password: ")
    admin_data = {
        "admin_id": admin_id,
        "password": password
    }
    with open("data/admin_data.json", "w") as file:
        json.dump(admin_data, file, indent=4)
    console.print(
        Panel(
            "[bold green]Admin account created successfully![/bold green]",
            title="✓ SUCCESS",
            width=50
        )
    )
# create_admin()
def admin_login():
    while True:
        console.print(
            Panel(
                "[bold cyan]ADMIN LOGIN[/bold cyan]",
                title="🔐 FOODFLOW",
                width=50
            )
        )
        print("1. Login")
        print("2. Create Admin ID")
        print("3. Back")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            if not os.path.exists("data/admin_data.json"):
                print("\nPlease create Admin ID and Password first.")
                continue
            with open("data/admin_data.json", "r") as file:
                content = file.read()
            if content.strip() == "":
                print("\nPlease create Admin ID and Password first.")
                continue
            admin_data = json.loads(content)
            attempts = 0
            while attempts < 2:
                admin_id = input("\nEnter Login ID: ")
                password = input("Enter Password: ")
                if (
                    admin_id == admin_data["admin_id"]
                    and password == admin_data["password"]
                ):
                    print("\nLogin Successful!")
                    admin_panel()
                    break
                else:
                    attempts += 1
                    print("\nInvalid Admin ID or Password!")
                    print("Attempts left:", 2 - attempts)
            if attempts == 2:
                print("\n2 attempts completed!")
                print("Access Denied!")
        elif choice == "2":
            create_admin()
        elif choice == "3":
            print("\nReturning to Main Menu...")
            break
        else:
            print("\nInvalid choice!")
# admin_login()
def view_orders():
    with open("data/orders_data.json", "r") as file:
        orders = json.load(file)
    if len(orders) == 0:
        print("\nNo orders found.")
        return
    print("\n========== ALL ORDERS ==========")
    for order in orders:
        print("\n-----------------------------------")
        print("Order ID        :", order["order_id"])
        # Customer details
        if "customer" in order:
            print("Customer Name   :", order["customer"]["name"])
            print("Mobile          :", order["customer"]["mobile"])
            print("Address         :", order["customer"]["address"])
        else:
            print("Customer Name   : Not Available")
            print("Mobile          : Not Available")
            print("Address         : Not Available")
        print("Order Status    :", order["status"])
        # Delivery status
        if "delivery_status" in order:
            print("Delivery Status :", order["delivery_status"])
        else:
            print("Delivery Status : Pending")
        print("\nItems:")
        for item in order["items"]:
            amount = item["price"] * item["quantity"]
            print(
                item["name"],
                "x",
                item["quantity"],
                "₹",
                amount
            )
        print("\nSubtotal        :", f"₹{order['subtotal']}")
        print(
            f"Discount ({order['discount_percent']}%) : "
            f"-₹{order['discount_amount']:.2f}"
        )
        print("Delivery Charge :", f"₹{order['delivery_charge']}")
        print("Total           :", f"₹{order['total']:.2f}")
def manage_delivery_status():
    with open("data/orders_data.json", "r") as file:
        orders = json.load(file)
    if len(orders) == 0:
        print("\nNo orders found.")
        return
    print("\n========== DELIVERY STATUS ==========")
    for order in orders:
        print(
            "Order ID:",
            order["order_id"],
            "| Delivery Status:",
            order["delivery_status"]
        )
    order_id = int(input("\nEnter Order ID: "))
    for order in orders:
        if order["order_id"] == order_id:
            print("\nOrder ID:", order["order_id"])
            print("Current Status:", order["delivery_status"])
            print("\n1. Out for Delivery")
            print("2. Delivered")
            print("3. Back")
            choice = input("\nEnter your choice: ")
            if choice == "1":
                order["delivery_status"] = "Out for Delivery"
            elif choice == "2":
                order["delivery_status"] = "Delivered"
            elif choice == "3":
                return
            else:
                print("Invalid choice!")
                return
            with open("data/orders_data.json", "w") as file:
                json.dump(orders, file, indent=4)
            print("\nDelivery status updated successfully!")
            print("New Status:", order["delivery_status"])
            return
    print("\nOrder ID not found.")
def add_food():
    with open("data/menu_data.json", "r") as file:
        menu = json.load(file)
    print("\n========== ADD FOOD ==========")
    food_id = int(input("Enter Food ID: "))
    name = input("Enter Food Name: ")
    category = input("Enter Category: ")
    price = int(input("Enter Price: ₹"))
    rating = float(input("Enter Rating: "))
    food = {
        "id": food_id,
        "name": name,
        "category": category,
        "price": price,
        "rating": rating
    }
    menu.append(food)
    with open("data/menu_data.json", "w") as file:
        json.dump(menu, file, indent=4)
    print("\nFood added successfully!")
    print("Food Name :", name)
    print("Food ID   :", food_id)
def remove_food():
    with open("data/menu_data.json", "r") as file:
        menu = json.load(file)
    if len(menu) == 0:
        print("\nNo food available.")
        return
    print("\n========== REMOVE FOOD ==========")
    for food in menu:
        print(
            "ID:", food["id"],
            "|",
            food["name"],
            "| ₹", food["price"]
        )
    food_id = int(input("\nEnter Food ID to remove: "))
    for food in menu:
        if food["id"] == food_id:
            print("\nFood Found:")
            print("Food Name :", food["name"])
            print("Price     :", f"₹{food['price']}")
            choice = input("\nAre you sure you want to remove this food? (yes/no): ")
            if choice.lower() == "yes":
                menu.remove(food)
                with open("data/menu_data.json", "w") as file:
                    json.dump(menu, file, indent=4)
                print("\nFood removed successfully!")
            else:
                print("\nFood removal cancelled.")
            return
    print("\nFood ID not found.")
def admin_panel():
    while True:
        print("\n========== ADMIN PANEL ==========")
        print("1. View Orders")
        print("2. Manage Delivery Status")
        print("3. Manage Food Menu")
        print("4. Logout")
        choice = input("Enter your choice: ")
        if choice == "1":
            view_orders()
        elif choice == "2":
            manage_delivery_status()
        elif choice == "3":
            print("\n========== FOOD MANAGEMENT ==========")
            print("1. View Food")
            print("2. Add Food")
            print("3. Remove Food")
            print("4. Back")
            food_choice = input("Enter your choice: ")
            if food_choice == "1":
                display_menu()
            elif food_choice == "2":
                add_food()
            elif food_choice == "3":
                remove_food()
            elif food_choice == "4":
                continue
            else:
                print("Invalid choice!")
        elif choice == "4":
            print("Logged out successfully!")
            break
        else:
            print("Invalid choice!")