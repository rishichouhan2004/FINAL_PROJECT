import smtplib
import ssl
from email.message import EmailMessage
def send_receipt_email(customer_email, pdf_path, order_id):
    sender_email = "rishichouhan2004@gmail.com"
    app_password = "qcvvemjatqjxpisd"
    message = EmailMessage()
    message["Subject"] = f"FOODFLOW Order Receipt - {order_id}"
    message["From"] = sender_email
    message["To"] = customer_email
    message.set_content(
        f"""Hello,
Thank you for ordering from FOODFLOW.
Your order #{order_id} has been confirmed.
Please find your FOODFLOW receipt attached with this email.
Thank you for choosing FOODFLOW!
"""
    )
    with open(pdf_path, "rb") as file:
        pdf_data = file.read()
    message.add_attachment(
        pdf_data,
        maintype="application",
        subtype="pdf",
        filename=f"FOODFLOW_{order_id}.pdf"
    )
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender_email, app_password)
        server.send_message(message)
    print("\nReceipt emailed successfully!")
    print("Sent To:", customer_email)