# What this script does:
# - Define a list of numbers in 'values' (this would be the tide gauge values)
# - The threshold number would be the lowest point on Saibai (currently something arbitrary)
# - We then loop over each value over a period of time, if it's greater than the threshold, we alert
# - Otherwise it remains within normal range

# IMPORTANT - This file has had ALL credentials and private values required for operation replaced
# with clear placeholders. The script is NOT functional until you provide your own credentials.

import smtplib
from email.mime.text import MIMEText
import random
import time
import tkinter as tk
from tkinter import messagebox
from twilio.rest import Client  # <-- Added for sending SMS alerts

values = [random.randint(1, 100) for _ in range(5)]   # <-- Where our input is

threshold = 60  # <-- Again, arbitrary, but any number above this will trigger an alert


def email_alert(value, threshold, index):   # All of this could easily be replaced with AWS SES
                                            # But for the sake of simplicity hard-coding works better
    sender_email = "your_email@example.com"
    receiver_email = "recipient@example.com"
    password = "xxxx xxxx xxxx xxxx"

    # Email content
    subject = "⚠️ Threshold Surpassed - Alert Triggered"
    body = f"⚠️ ALERT value {value} (at index {index}) exceeded threshold of {threshold}"

    # Building the email
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    # Utilising Gmail SMTP server
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, password)
        server.send_message(msg)
        print(f"📧 Email sent to {receiver_email} regarding value {value}.")


def sms_alert(value, threshold, index):   # Similar to email, but for SMS
    # Twilio account credentials (replace with real ones from dashboard)
    account_sid = "extdfcyhgvujbiknuou89y7t6g5rfydcf"
    auth_token = "vgujhby8ifvo9yhgbiybg"
    from_number = "+xxxxxxxxxxx"  # Twilio number
    to_number = "+614xxxxxxxx"    # Your number (use country code)

    # Create the Twilio client
    client = Client(account_sid, auth_token)

    # SMS content
    body = f"⚠️ ALERT: Value {value} (at index {index}) exceeded threshold of {threshold}"

    # Send the SMS
    message = client.messages.create(
        body=body,
        from_=from_number,
        to=to_number
    )

    print(f"📱 SMS sent to {to_number} regarding value {value}.")


# Quick login test
# This checks that the script can actually connect to Gmail and log in.
# If this prints "✅ Login successful!" in the terminal, we’re good
try:
    sender_email = "your_email@example.com"
    password = "xxxx xxxx xxxx xxxx"

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, password)
        print("✅ Login successful!")  # Means credentials and connection work fine
except Exception as e:
    print(f"❌ Login failed: {e}")


# Show generated values before we start checking
print(f"Generated tide gauge values: {values}\n")

# We now look at each value one by one:
# - Enumarate gives us both the position (index) and the number (value)
# - start=1 makes the index human friendly (begins counter at 1 instead of 0 haha)
for index, value in enumerate(values, start=1):
    time.sleep(1)
    if value > threshold:
        print(f"⚠️ Alert: Value {value} (at index {index}) exceeds threshold {threshold}")  # This shows the actual number, it's position, and the threshold

        print(f"📨 Alert triggered for value {value}.\n")
        email_alert(value, threshold, index) # Email alert sends when threshold is passed
        sms_alert(value, threshold, index)   # SMS alert sends when threshold is passed
    else:  
        print(f"✅ Value {value} (at index {index}) is within normal range")

