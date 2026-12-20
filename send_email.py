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
        "5:30-6:50": "DGS, CALCII, Minto:E218",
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
        "2:30-3:50": "Lec, Tmwrk + cmmctn CRX:C407",
        "4:00-5:20": "Lec, Tmwrk + cmmctn CRX:C407",
        "5:30-6:50": "Trav, OHH, DEV",
        "7:00-8:20": "Prac, OHH, DEV",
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

# Macro targets for 240 lb arm wrestler (242 lb class recomp, >22% BF)
MACRO_TARGETS = {
    "gym_day": {  # Monday, Tuesday, Wednesday, Friday
        "day_type": "Morning Gym Session (6:30 - 8:00 AM)",
        "calories": "2,850 - 3,100 kcal",
        "protein": "195g",
        "carbs": "355g",
        "fats": "85g",
        "timing_notes": [
            "6:00 AM (Pre-Gym): 35g fast carbs + 25g protein (banana + whey shake)",
            "8:15 AM (Post-Gym): 90g complex carbs + 50g protein (oats/rice + eggs/meat)",
            "Rest of Day: Spread remaining ~230g carbs, 120g protein, and 85g fats across 2-3 meals",
        ],
    },
    "club_day": {  # Thursday
        "day_type": "Club Practice Day",
        "calories": "2,950 - 3,100 kcal",
        "protein": "195g",
        "carbs": "370g",
        "fats": "80g",
        "timing_notes": [
            "2 Hours Pre-Practice: 110g carbs + 45g protein for sustained forearm endurance",
            "45 Mins Pre-Practice: 15g collagen peptides + 50mg Vitamin C for tendon support",
            "Post-Practice: 50g protein + 60g carbs to kickstart recovery",
        ],
    },
    "rest_day": {  # Saturday, Sunday
        "day_type": "Active Recovery / Rest Day",
        "calories": "2,550 - 2,700 kcal",
        "protein": "195g",
        "carbs": "265g",
        "fats": "85g",
        "timing_notes": [
            "Lower carbs by ~90g to keep body fat trending down while holding 240 lbs",
            "Keep protein at 195g across 3-4 meals to maintain tendon and muscle repair",
            "Focus on hydration (1+ gallon water) and electrolytes",
        ],
    },
}


def get_daily_macros(day_name: str) -> str:
    """Returns a formatted string of today's macro targets for email output."""
    day_lower = day_name.lower()

    if day_lower in ["monday", "tuesday", "wednesday", "friday"]:
        plan = MACRO_TARGETS["gym_day"]
    elif day_lower == "thursday":
        plan = MACRO_TARGETS["club_day"]
    else:
        plan = MACRO_TARGETS["rest_day"]

    notes_formatted = "\n".join(f"  - {note}" for note in plan["timing_notes"])

    return (
        f"=== NUTRITION & MACROS ({plan['day_type']}) ===\n"
        f"Calories: {plan['calories']}\n"
        f"Protein:  {plan['protein']} | Carbs: {plan['carbs']} | Fats: {plan['fats']}\n"
        f"Key Timing:\n{notes_formatted}"
    )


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

# Get today's macro plan
formatted_macros = get_daily_macros(day)

# Email setup
email_address = os.environ.get("EMAIL_USER")
app_password = os.environ.get("EMAIL_PASS")

msg = EmailMessage()
msg["Subject"] = f"Automated Daily Schedule & Macros - {day}"
msg["From"] = email_address
msg["To"] = email_address
msg.set_content(
    f"Hi! Here is your updated schedule for {day}:\n\n"
    f"=== TODAY'S SCHEDULE ===\n"
    f"{formatted_schedule}\n\n"
    f"{formatted_macros}\n\n"
    f"Sent at: {now.strftime('%I:%M %p %Z')}"
)

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(email_address, app_password)
    smtp.send_message(msg)
    print(f"Sent email at: {now.strftime('%Y-%m-%d %I:%M %p %Z')}")

