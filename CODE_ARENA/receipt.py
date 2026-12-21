import json
import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
def generate_receipt():
    # Load latest order 
    with open("data/orders_data.json", "r") as file:
        orders = json.load(file)
    if len(orders) == 0:
        print("\nPlease place an order first to generate a receipt.")
        return
    order = orders[-1]
    customer = order["customer"]
    # Create receipt folder
    os.makedirs("receipts", exist_ok=True)
    file_name = f"FOODFLOW_{order['order_id']}.pdf"
    file_path = os.path.join("receipts", file_name)
    # PDF setup
    pdf = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )
    # Colors
    navy = colors.HexColor("#0F172A")
    teal = colors.HexColor("#0F766E")
    light = colors.HexColor("#F1F5F9")
    border = colors.HexColor("#CBD5E1")
    green = colors.HexColor("#15803D")
    styles = getSampleStyleSheet()
    title = ParagraphStyle(
        "title", parent=styles["Title"],
        fontSize=24, textColor=colors.white,
        alignment=TA_CENTER
    )
    normal = ParagraphStyle(
        "normal", parent=styles["Normal"],
        fontSize=8.5, textColor=colors.HexColor("#1E293B")
    )
    center = ParagraphStyle(
        "center", parent=normal, alignment=TA_CENTER
    )
    right = ParagraphStyle(
        "right", parent=normal, alignment=TA_RIGHT
    )
    section = ParagraphStyle(
        "section", parent=styles["Heading2"],
        fontSize=11, textColor=teal,
        spaceAfter=6
    )
    story = []
    # Header
    header = Table([
        [Paragraph("FOODFLOW", title)],
        ["ONLINE FOOD ORDERING SYSTEM"]
    ], colWidths=[174 * mm])
    header.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), navy),
        ("TEXTCOLOR", (0, 1), (-1, 1), colors.HexColor("#CCFBF1")),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
    ]))
    story += [header, Spacer(1, 12)]
    # Order information
    story.append(Paragraph("ORDER RECEIPT", section))
    info = [
        ["Order ID", f"#{order['order_id']}"],
        ["Date", order.get("order_date", "N/A")],
        ["Time", order.get("order_time", "N/A")],
        ["Payment", "Cash on Delivery"]
    ]
    table = Table(info, colWidths=[40 * mm, 134 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), light),
        ("BOX", (0, 0), (-1, -1), 0.6, border),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
    ]))
    story += [table, Spacer(1, 12)]
    # Customer details
    story.append(Paragraph("CUSTOMER DETAILS", section))
    customer_info = [
        ["Name", customer["name"]],
        ["Mobile", customer["mobile"]],
        ["Email", customer.get("email", "N/A")],
        ["Address", customer["address"]]
    ]

    table = Table(customer_info, colWidths=[40 * mm, 134 * mm])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), light),
        ("BOX", (0, 0), (-1, -1), 0.6, border),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
    ]))
    story += [table, Spacer(1, 12)]
    # Food items
    story.append(Paragraph("ORDER ITEMS", section))
    items = [["#", "Food Item", "Qty", "Price", "Amount"]]
    for number, item in enumerate(order["items"], 1):
        amount = item["price"] * item["quantity"]
        items.append([
            str(number),
            item["name"],
            str(item["quantity"]),
            f"₹{item['price']:.2f}",
            f"₹{amount:.2f}"
        ])
    table = Table(
        items,
        colWidths=[10 * mm, 80 * mm, 18 * mm, 30 * mm, 36 * mm]
    )
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), teal),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, light]),
        ("BOX", (0, 0), (-1, -1), 0.6, border),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
        ("ALIGN", (2, 0), (-1, -1), "RIGHT"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
    ]))
    story += [table, Spacer(1, 12)]
    # Bill
    story.append(Paragraph("BILL SUMMARY", section))
    bill = [
        ["Subtotal", f"₹{order['subtotal']:.2f}"],
        [f"Discount ({order['discount_percent']}%)",
         f"- ₹{order['discount_amount']:.2f}"],
        ["Delivery Charge", f"₹{order['delivery_charge']:.2f}"],
        ["GRAND TOTAL", f"₹{order['total']:.2f}"]
    ]
    table = Table(bill, colWidths=[115 * mm, 59 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -2), light),
        ("BACKGROUND", (0, -1), (-1, -1),
         colors.HexColor("#CCFBF1")),
        ("BOX", (0, 0), (-1, -1), 0.6, border),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("TEXTCOLOR", (0, -1), (-1, -1), green),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, -1), (-1, -1), 13),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7)
    ]))
    story += [table, Spacer(1, 12)]
    # Status
    status = Table([
        ["Order Status", order.get("status", "Order Placed"),
         "Delivery", order.get("delivery_status", "Pending")]
    ], colWidths=[35 * mm, 55 * mm, 30 * mm, 54 * mm])
    status.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), light),
        ("BOX", (0, 0), (-1, -1), 0.6, border),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("TEXTCOLOR", (1, 0), (1, 0), green),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
    ]))
    story += [
        status,
        Spacer(1, 15),
        Paragraph(
            "Thank you for choosing FOODFLOW!",
            ParagraphStyle(
                "footer", parent=normal,
                fontSize=10, textColor=teal,
                alignment=TA_CENTER
            )
        )
    ]
    # Generate PDF
    pdf.build(story)
    return file_path
    print("\n========================================")
    print("       RECEIPT GENERATED SUCCESSFULLY")
    print("========================================")
    print("Receipt File :", file_name)
    print("Location     :", file_path)
    print("========================================")
# generate_receipt()