from rich.console import Console
from rich.panel import Panel

from menu import customer_menu
from admin import admin_login

console = Console()


while True:

    console.print(
        Panel(
            "[bold cyan]🍔 FOODFLOW[/bold cyan]\n"
            "ONLINE FOOD ORDERING SYSTEM",
            title="WELCOME",
            width=55
        )
    )

    print("1. Customer")
    print("2. Admin")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        customer_menu()

    elif choice == "2":
        admin_login()

    elif choice == "3":
        console.print(
            Panel(
                "[bold green]Thank you for using FOODFLOW![/bold green]\n\n"
                "Have a great day!",
                title="GOODBYE",
                width=50
            )
        )
        break

    else:
        print("\nInvalid choice. Please try again.")