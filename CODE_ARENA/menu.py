import json
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from cart import add_to_cart,view_cart,cart
from tracking import track_order
console = Console()
def load_menu():
    with open("data/menu_data.json", "r") as file:
        menu = json.load(file)
    return menu
def display_menu():
    menu = load_menu()
    # Welcome Panel
    console.print()
    console.print(
        Panel(
            "[bold yellow]🍔 FOODFLOW[/bold yellow]\n"
            "[bold white]ONLINE FOOD ORDERING SYSTEM[/bold white]\n\n"
            "[cyan]Fresh Food  •  Great Taste  •  Happy Moments[/cyan]",
            title="[bold green]WELCOME TO FOODFLOW[/bold green]",
            subtitle="[dim]Enjoy Your Meal![/dim]",
            border_style="bright_blue",
            width=65,
            padding=(1, 2)
        )
    )
    console.print()
    # Food Table
    table = Table(
        title="[bold yellow]🍽️  AVAILABLE FOOD ITEMS[/bold yellow]",
        border_style="cyan",
        header_style="bold bright_cyan",
        show_lines=True,
        padding=(0, 1)
    )

    table.add_column(
        "ID",
        justify="center",
        style="bold cyan",
        width=5
    )
    table.add_column(
        "Food Name",
        style="bold white",
        width=25
    )
    table.add_column(
        "Category",
        justify="center",
        style="yellow",
        width=15
    )
    table.add_column(
        "Price",
        justify="right",
        style="green",
        width=10
    )
    table.add_column(
        "Rating",
        justify="center",
        style="magenta",
        width=12
    )
    for food in menu:
        table.add_row(
            f"#{food['id']}",
            f"🍴 {food['name']}",
            food["category"],
            f"₹{food['price']}",
            f"⭐ {food['rating']}"
        )
    console.print(table)
    console.print()
    # Footer
    console.print(
        Panel(
            f"[bold green]✓ {len(menu)} Food Items Available[/bold green]\n"
            "[dim]Select your favorite food and place your order![/dim]",
            border_style="green",
            width=65
        )
    )
# display_menu()
def search_food():
    menu = load_menu()
    search = input("\n🔎 Enter food name to search: ").lower()
    found = []
    for food in menu:
        if search in food["name"].lower():
            found.append(food)
    if len(found) > 0:
        console.print(
            Panel(
                f'[bold green]✓ We found {len(found)} food item(s) for "{search}"[/bold green]',
                title="🔎 SEARCH RESULT",
                border_style="green",
                width=65
            )
        )
        table = Table(
            border_style="cyan",
            header_style="bold bright_cyan",
            show_lines=True
        )
        table.add_column("ID", justify="center")
        table.add_column("Food Name")
        table.add_column("Category")
        table.add_column("Price", justify="right")
        table.add_column("Rating", justify="center")
        for food in found:
            table.add_row(
                f"#{food['id']}",
                f"🍴 {food['name']}",
                food["category"],
                f"₹{food['price']}",
                f"⭐ {food['rating']}"
            )
        console.print(table)
        food_id = int(input("\nEnter Food ID to add to cart: "))
        quantity = int(input("Enter Quantity: "))
        for food in found:
            if food["id"] == food_id:

                add_to_cart(food, quantity)

                return

        print("Food ID not found.")
    else:
        console.print(
            Panel(
                f'[bold yellow]😔 Sorry! We couldn\'t find "{search}" in our menu.[/bold yellow]\n\n'
                "[cyan]💡 Try searching for:[/cyan]\n"
                "Pizza • Burger • Biryani • Pasta • Coffee",
                title="🔎 SEARCH RESULT",
                border_style="yellow",
                width=65
            )
        )
# search_food()
def select_food(menu):
    food_id = int(input("\nEnter Food ID to add to cart: "))
    for food in menu:
        if food["id"] == food_id:
            quantity = int(input("Enter Quantity: "))
            if quantity > 0:
                add_to_cart(food, quantity)
            else:
                print("Quantity must be greater than 0.")
            return
    print("Food ID not found.")
def add_food_from_search(found):
    food_id = int(input("\nEnter Food ID to add to cart: "))
    for food in found:
        if food["id"] == food_id:
            quantity = int(input("Enter Quantity: "))
            if quantity > 0:
                add_to_cart(food, quantity)
            else:
                print("Quantity must be greater than 0.")
            return
    print("Food ID not found in search results.")

def customer_menu():
    while True:
        print("\n========== CUSTOMER MENU ==========")
        print("1. View Food Menu")
        print("2. Search Food")
        print("3. View Cart")
        print("4. Track Order")
        print("5. Generate Receipt")
        print("6. Help & Support")
        print("7. Exit")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            display_menu()
        elif choice == "2":
            search_food()
        elif choice == "3":
            result = view_cart()
            if result == "add_more":
                menu = load_menu()
                display_menu()
                select_food(menu)
            elif result == "back":
                continue
        elif choice == "4":
             track_order()
        elif choice == "5":
            from receipt import generate_receipt
            from email_service import send_receipt_email
            import json
            pdf_path = generate_receipt()
            if pdf_path:
                with open("data/orders_data.json", "r") as file:
                    orders = json.load(file)
                latest_order = orders[-1]
                customer_email = latest_order["customer"]["email"]
                order_id = latest_order["order_id"]
                send_receipt_email(
                    customer_email,
                    pdf_path,
                    order_id
                )
        elif choice == "6":
            from help_support import help_support
            help_support()   
        elif choice == "7":
            console.print(
        Panel(
            "[bold green]Thank you for using FOODFLOW![/bold green]\n\n"
            "We hope to serve you again soon.",
            title="GOODBYE",
            width=50
             )
         )
            break
        else:
            print("Invalid choice. Please try again.")
# customer_menu()