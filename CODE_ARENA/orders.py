import json
import random
from datetime import datetime
from cart import cart, calculate_total
from receipt import generate_receipt
def checkout():
    if len(cart) == 0:
        print("Your cart is empty. Please add food first.")
        return
    print("\n========== CHECKOUT ==========")
    print("Items in your cart:")
    for item in cart:
        print(
            item["name"],
            "x",
            item["quantity"],
            "₹",
            item["price"] * item["quantity"]
        )
    subtotal, discount_percent, discount_amount, delivery_charge, total = calculate_total()
    print("\n-----------------------------")
    print("Subtotal        :", f"₹{subtotal}")
    print(f"Discount ({discount_percent}%) : -₹{discount_amount:.2f}")
    print("Delivery Charge :", f"₹{delivery_charge}")
    print("-----------------------------")
    print("TOTAL           :", f"₹{total:.2f}")
    print()
    
    print("\n========== CUSTOMER DETAILS ==========")
    customer_name = input("Enter Customer Name : ")
    mobile = input("Enter Mobile Number : ")
    email = input("Enter Email Address : ")
    address = input("Enter Delivery Address : ")
    print("\n1. Confirm Order")
    print("2. Cancel")
    choice = input("\nEnter your choice: ")
    if choice == "1":
        order_id = random.randint(1000, 9999)
        current_date = datetime.now().strftime("%d %B %Y")
        current_time = datetime.now().strftime("%I:%M %p")
        order = {
            "order_id":order_id,
            "order_date":current_date,
            "order_time":current_time,
            "customer":{
                "name":customer_name,
                "mobile":mobile,
                "email":email,
                "address": address
            },
            "items": cart.copy(),
            "subtotal": subtotal,
            "discount_percent": discount_percent,
            "discount_amount": discount_amount,
            "delivery_charge": delivery_charge,
            "total": total,
            "status": "Order Placed",
            "delivery_status": "Pending"
        }
        with open("data/orders_data.json", "r") as file:
            orders = json.load(file)
        
        orders.append(order)
        with open("data/orders_data.json", "w") as file:
            json.dump(orders, file, indent=4)
        print("\nOrder confirmed successfully!")
        print("Order ID:", order_id)

        cart.clear()
        print("Cart cleared successfully!")
    elif choice == "2":
        print("\nCheckout cancelled.")
    else:
        print("\nInvalid choice.")