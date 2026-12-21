from rich.console import Console
from rich.table import Table
from rich.panel import Panel
console = Console()
def help_support():
    console.print(
        Panel(
            "[bold cyan]FOODFLOW HELP & SUPPORT[/bold cyan]\n\n"
            "Please read the following information before placing an order.",
            title="HELP & SUPPORT",
            width=75
        )
    )
    table = Table(
        title="FOODFLOW INFORMATION & POLICIES",
        show_lines=True
    )
    table.add_column("Topic", style="bold cyan", width=22)
    table.add_column("Information", width=50)
    table.add_row(
        "Ordering",
        "Select food items, add them to your cart and proceed to checkout."
    )
    table.add_row(
        "Payment",
        "Currently, FOODFLOW supports Cash on Delivery (COD) only."
    )
    table.add_row(
        "Delivery",
        "Delivery status can be checked from the Track Order option."
    )
    table.add_row(
        "Cancellation",
        "Orders cannot be cancelled after the order has been confirmed."
    )
    table.add_row(
        "Receipt",
        "A PDF receipt can be generated after placing an order and is sent to the registered email."
    )
    table.add_row(
        "Customer Details",
        "Please provide a valid name, mobile number, email and delivery address."
    )
    table.add_row(
        "Food Availability",
        "Food items are subject to availability in the FOODFLOW menu."
    )
    table.add_row(
    "Customer Support",
    "Email: support@foodflow.example\n"
    "Phone: +91 1800-000-0000\n"
    "Support Hours: 9:00 AM - 9:00 PM"
    )
    console.print(table)
    console.print(
        Panel(
            "[bold green]Thank you for choosing FOODFLOW![/bold green]\n"
            "We appreciate your order.",
            title="FOODFLOW",
            width=75
        )
    )

if __name__ == "__main__":
    help_support()