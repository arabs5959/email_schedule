from datetime import datetime
from zoneinfo import ZoneInfo
import smtplib
from email.message import EmailMessage
import os

# Schedule housing
schedule = {
    "Monday": {
        "8:30-9:50": "free",
        "10:00-11:20": "free",
        "11:30-12:50": "free",
        "1:00-2:20": "free",
        "2:30-3:50": "free",
        "4:00-5:20": "free",
        "5:30-6:50": "free",
        "7:00-8:20": "free",
    },
    "Tuesday": {
        "8:30-9:50": "free",
        "10:00-11:20": "free",
        "11:30-12:50": "free",
        "1:00-2:20": "free",
        "2:30-3:50": "free",
        "4:00-5:20": "free",
        "5:30-6:50": "free",
        "7:00-8:20": "free",
    },
    "Wednesday": {
        "8:30-9:50": "free",
        "10:00-11:20": "free",
        "11:30-12:50": "free",
        "1:00-2:20": "free",
        "2:30-3:50": "free",
        "4:00-5:20": "free",
        "5:30-6:50": "free",
        "7:00-8:20": "free",
    },
    "Thursday": {
        "8:30-9:50": "free",
        "10:00-11:20": "free",
        "11:30-12:50": "free",
        "1:00-2:20": "free",
        "2:30-3:50": "free",
        "4:00-5:20": "free",
        "5:30-6:50": "free",
        "7:00-8:20": "free",
    },
    "Friday": {
        "8:30-9:50": "free",
        "10:00-11:20": "free",
        "11:30-12:50": "free",
        "1:00-2:20": "free",
        "2:30-3:50": "free",
        "4:00-5:20": "free",
        "5:30-6:50": "free",
        "7:00-8:20": "free",
    },
}

# Get current time in EST/EDT
now = datetime.now(ZoneInfo("America/New_York"))
day = now.strftime("%A")

# Look up today's schedule and format it neatly
todays_slots = schedule.get(day, {})
if todays_slots:
    formatted_schedule = "\n".join(
        f"  {time}: {activity}" for time, activity in todays_slots.items()
    )
else:
    formatted_schedule = "  No schedule set for today!"

# Email setup
email_address = os.environ.get("EMAIL_USER")
app_password = os.environ.get("EMAIL_PASS")

msg = EmailMessage()
msg["Subject"] = f"Automated Daily Schedule - {day}"
msg["From"] = email_address
msg["To"] = email_address
msg.set_content(
    f"Hi! Here is your updated schedule for {day}:\n\n"
    f"{formatted_schedule}\n\n"
    f"Sent at: {now.strftime('%I:%M %p %Z')}"
)

with smtplib.SMTP_SSL("https://gmail.com", 465) as smtp:
    smtp.login(email_address, app_password)
    smtp.send_message(msg)
    print(f"Sent email at: {now.strftime('%Y-%m-%d %I:%M %p %Z')}")

