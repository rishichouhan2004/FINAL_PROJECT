from rich.console import Console
from rich.table import Table
from rich.panel import Panel
import random
console = Console()
cart = []
discount_percent = 0
def add_to_cart(food, quantity):
    for item in cart:
        if item["id"] == food["id"]:
            item["quantity"] += quantity
            console.print(
                Panel(
                    f"[bold green]✓ Quantity updated successfully![/bold green]\n\n"
                    f"{food['name']} × {item['quantity']}",
                    title="CART",
                    width=50
                )
            )
            return
    cart_item = {
        "id": food["id"],
        "name": food["name"],
        "category": food["category"],
        "price": food["price"],
        "rating": food["rating"],
        "quantity": quantity
    }
    cart.append(cart_item)
    console.print(
        Panel(
            f"[bold green]✓ Food added to cart![/bold green]\n\n"
            f"Food: {food['name']}\n"
            f"Quantity: {quantity}\n"
            f"Price: ₹{food['price']}",
            title="CART",
            width=50
        )
    )
def calculate_subtotal():

    subtotal = 0
    for item in cart:
        subtotal += item["price"] * item["quantity"]
    return subtotal
def calculate_discount(subtotal):
    global discount_percent
    if subtotal == 0:
        return 0, 0
    if discount_percent == 0:
        discount_percent = random.choice([5, 10, 15, 20])
    discount_amount = subtotal * discount_percent / 100
    return discount_percent, discount_amount
def calculate_delivery_charge():
    if len(cart) == 0:
        return 0
    return 40
def calculate_total():
    subtotal = calculate_subtotal()
    discount_percent, discount_amount = calculate_discount(subtotal)
    delivery_charge = calculate_delivery_charge()
    total = subtotal - discount_amount + delivery_charge
    return (
        subtotal,
        discount_percent,
        discount_amount,
        delivery_charge,
        total
    )
def view_cart():
    if len(cart) == 0:
        console.print(
            Panel(
                "[bold yellow]🛒 Your cart is empty![/bold yellow]\n\n"
                "Please add food items first.",
                title="YOUR CART",
                width=55
            )
        )
        return
    table = Table(title="YOUR CART")
    table.add_column("ID", justify="center")
    table.add_column("Food Name")
    table.add_column("Qty", justify="center")
    table.add_column("Price", justify="right")
    table.add_column("Amount", justify="right")
    for item in cart:
        amount = item["price"] * item["quantity"]

        table.add_row(
            str(item["id"]),
            item["name"],
            str(item["quantity"]),
            f"₹{item['price']}",
            f"₹{amount}"
        )
    console.print(table)
    (
        subtotal,
        discount_percent,
        discount_amount,
        delivery_charge,
        total
    ) = calculate_total()
    console.print()
    console.print(f"Subtotal        : ₹{subtotal}")
    console.print(
        f"Discount ({discount_percent}%) : -₹{discount_amount:.2f}"
    )
    console.print(f"Delivery Charge : ₹{delivery_charge}")
    console.print(f"[bold green]TOTAL           : ₹{total:.2f}[/bold green]")
    print("\n1. Add More Food")
    print("2. Remove Item")
    print("3. Update Quantity")
    print("4. Proceed to Checkout")
    print("5. Back")
    choice = input("\nEnter your choice: ")
    if choice == "1":
      return "add_more"
    elif choice == "2":
        food_id = int(input("\nEnter Food ID to remove: "))
        remove_item(food_id)
        return
    elif choice == "3":
        food_id = int(input("\nEnter Food ID: "))
        new_quantity = int(input("Enter New Quantity: "))
        update_quantity(food_id, new_quantity)
        return
    elif choice == "4":
        from orders import checkout
        checkout()
        return
    elif choice == "5":
        return "back"
def remove_item(food_id):
    for item in cart:
        if item["id"] == food_id:
            cart.remove(item)
            console.print(
                Panel(
                    f"[bold green]✓ Item removed successfully![/bold green]\n\n"
                    f"{item['name']}",
                    title="CART",
                    width=50
                )
            )
            return True
    console.print(
        "[bold red]⚠ Food ID not found in cart![/bold red]"
    )
    return False
def update_quantity(food_id, quantity):
    for item in cart:
        if item["id"] == food_id:
            if quantity <= 0:
                cart.remove(item)

                console.print(
                    "[bold green]✓ Item removed from cart![/bold green]"
                )
            else:
                item["quantity"] = quantity

                console.print(
                    "[bold green]✓ Quantity updated successfully![/bold green]"
                )
            return True
    console.print(
        "[bold red]⚠ Food ID not found in cart![/bold red]"
    )
    return False
def get_cart():
    return cart