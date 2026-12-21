import json
from cart import cart
def track_order():
    if len(cart) > 0:
        print("\n========== ORDER TRACKING ==========")
        print("Please go to View Cart and confirm your order first.")
        return
    with open("data/orders_data.json", "r") as file:
        orders = json.load(file)
    if len(orders) == 0:
        print("\nNo order found.")
        return
    latest_order = orders[-1]
    print("\n========== ORDER DETAILS ==========")
    print("Order ID :", latest_order["order_id"])
    print("Status   :", latest_order["status"])
    print("Delivery Status :", latest_order["delivery_status"])
    print("-----------------------------------")
    print("\n========== CUSTOMER DETAILS ==========")
    customer = latest_order["customer"]
    print("Name    :", customer["name"])
    print("Mobile  :", customer["mobile"])
    print("Email   :", customer["email"])
    print("Address :", customer["address"])
    print("\nItems:")
    for item in latest_order["items"]:
        amount = item["price"] * item["quantity"]
        print(
            item["name"],
            "x",
            item["quantity"],
            "₹",
            amount
        )
    print("-----------------------------------")
    print("Subtotal        :", f"₹{latest_order['subtotal']}")
    print(
        f"Discount ({latest_order['discount_percent']}%) : "
        f"-₹{latest_order['discount_amount']:.2f}"
    )
    print("Delivery Charge :", f"₹{latest_order['delivery_charge']}")
    print("-----------------------------------")
    print("Total           :", f"₹{latest_order['total']:.2f}")