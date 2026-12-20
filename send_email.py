#Make my schedual
from datetime import datetime
import smtplib
from email.message import EmailMessage
import os
#make a dictionary 
# day["time"] = thing


#schedual housing
monday = {
    "8:30-9:50" : "free",
    "10:00-11:20": "free",
    "11:30-12:50": "free",
    "1:00-2:20": "free",
    "2:30-3:50": "free",
    "4:00-5:20": "free",
    "5:30-6:50": "free",
    "7:00-8:20": "free"
}
tuesday = {
    "8:30-9:50" : "free",
    "10:00-11:20": "free",
    "11:30-12:50": "free",
    "1:00-2:20": "free",
    "2:30-3:50": "free",
    "4:00-5:20": "free",
    "5:30-6:50": "free",
    "7:00-8:20": "free"
}
wednesday = {
    "8:30-9:50" : "free",
    "10:00-11:20": "free",
    "11:30-12:50": "free",
    "1:00-2:20": "free",
    "2:30-3:50": "free",
    "4:00-5:20": "free",
    "5:30-6:50": "free",
    "7:00-8:20": "free"
}
thursday = {
    "8:30-9:50" : "free",
    "10:00-11:20": "free",
    "11:30-12:50": "free",
    "1:00-2:20": "free",
    "2:30-3:50": "free",
    "4:00-5:20": "free",
    "5:30-6:50": "free",
    "7:00-8:20": "free"
}
friday ={
    "8:30-9:50" : "free",
    "10:00-11:20": "free",
    "11:30-12:50": "free",
    "1:00-2:20": "free",
    "2:30-3:50": "free",
    "4:00-5:20": "free",
    "5:30-6:50": "free",
    "7:00-8:20": "free"
}
now = datetime.now()
day = now.strftime("%A")
week_day = [monday, tuesday, wednesday, thursday, friday]

#schedual reminders
msg = EmailMessage()
msg["Subject"] = "Automated Daily Schedual"
msg["From"] = "rabinowalex@gmail.com"
msg["Too"] = "rabinowalex@gmail.com"
msg.set_content(
    "Hi! Here is your updateded schedual for",
    now.strftime("%A"),
    "sent at: ",
    now
)


#email_address = "rabinowalex@gmail.com"
#app_passowrd = "cibi pelq dzjm epkj"
email_adress = os.environ.get("EMAIL_USER")
app_password = os.environ.get("EMAIL_PASS")

with smtplib.SMTP_SSL("https://gmail.com", 465) as smtp:
    smtp.login(email_adress, app_password)
    smtp.send_message(msg)
    print("Sent email at:",
           now,
           "local time.")