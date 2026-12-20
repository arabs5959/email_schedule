from datetime import datetime
from zoneinfo import ZoneInfo
import smtplib
from email.message import EmailMessage
import os

# Schedule housing
schedule = {
    "Monday": {
        "6:30-8:00": "gym",
        "8:30-9:50": "free",
        "10:00-11:20": "free",
        "11:30-12:50": "DGS, Lin Alg, SITE:J0106",
        "1:00-2:20": "free",
        "2:30-3:50": "Lec, Community Eng, SITE:C0136",
        "4:00-5:20": "free",
        "5:30-6:50": "Lec, Lin Alg, CBY:C03",
        "7:00-8:20": "free",
    },
    "Tuesday": {
        "6:30-8:00": "gym",
        "8:30-9:50": "Lec, Calc and Vec, SocSci:2005",
        "10:00-11:20": "free",
        "11:30-12:50": "Lec, Eng Des, SocSci:1007",
        "1:00-2:20": "free",
        "2:30-3:50": "Lec, Into Sus, CRX:C407",
        "4:00-5:20": "Lec, Into sus, CRX:C407",
        "5:30-6:50": "DGS, CALCII, Minto:E218 ",
        "7:00-8:20": "free",
    },
    "Wednesday": {
        "6:30-8:00": "gym",
        "8:30-9:50": "free",
        "10:00-11:20": "free",
        "11:30-12:50": "free",
        "1:00-2:20": "free",
        "2:30-3:50": "free",
        "4:00-5:20": "Lec, CALCII, Montpetit:203",
        "5:30-6:50": "Lec, Lin Alg, CBY:C03",
        "7:00-8:20": "DGS, Cal and Vec, Simard:430",
    },
    "Thursday": {
        "8:30-9:50": "LAB, Eng Des, STEM:150",
        "10:00-11:20": "LAB, Eng Des, STEM:150",
        "11:30-12:50": "free",
        "1:00-2:20": "free",
        "2:30-3:50": "Lec, Tmwrk + cmmctn CRX:C407 ",
        "4:00-5:20": "Lec, Tmwrk + cmmctn CRX:C407 ",
        "5:30-6:50": "free",
        "7:00-8:20": "free",
    },
    "Friday": {
        "6:30-8:00": "gym",
        "8:30-9:50": "free",
        "10:00-11:20": "Lec, Calc and Vec, SocSci:2005",
        "11:30-12:50": "free",
        "1:00-2:20": "Lec, Eng Des, CRX:C010",
        "2:30-3:50": "Lec, CALCII, Montpetit:203",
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

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(email_address, app_password)
    smtp.send_message(msg)
    print(f"Sent email at: {now.strftime('%Y-%m-%d %I:%M %p %Z')}")

