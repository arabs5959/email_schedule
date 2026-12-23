from datetime import datetime
from zoneinfo import ZoneInfo
import smtplib
from email.message import EmailMessage
import os
import urllib.request
import json
import csv

# Load schedule and reminders from data.json
with open("data.json", "r", encoding="utf-8") as f:
    saved_data = json.load(f)

schedule = saved_data.get("schedule", {})
reminders = saved_data.get("reminders", [])

# Daily Workout Routine Housing
workouts = {
    "Monday": {
        "focus": "Heavy Upper Body + Pronation",
        "exercises": [
            "1. Flat Barbell Bench Press: 4 x 5-6 (Rest 3m) - Main chest/tricep strength",
            "2. Weighted Neutral-Grip Pull-Ups: 4 x 5-8 (Rest 3m) - Lat & brachioradialis back pressure",
            "3. Chest-Supported Machine Row: 3 x 8-10 (Rest 2m) - Upper-back thickness",
            "4. Incline Dumbbell Press: 3 x 8-10 (Rest 2m) - Upper chest & shoulder stability",
            "5. Cable Rope Hammer Curls: 3 x 10-12 (Rest 90s) - Thumbs up; builds elbow-lock strength",
            "6. [ARM WRESTLING] Cable Pronation Pulls: 3 x 10 (Rest 90s) - Strap over thumb; pull back & turn palm down",
        ],
    },
    "Tuesday": {
        "focus": "Heavy Lower Body + Riser",
        "exercises": [
            "1. Barbell Back Squat: 4 x 5-6 (Rest 3m) - Core bracing & lower-body power",
            "2. Romanian Deadlift (RDL): 3 x 8-10 (Rest 2.5m) - Hamstrings & glutes",
            "3. Leg Press: 3 x 10-12 (Rest 2m) - Quad hypertrophy",
            "4. Seated or Lying Leg Curls: 3 x 10-12 (Rest 90s) - Knee stability & hamstring isolation",
            "5. Standing Calf Raises + Hanging Leg Raises: 3 x 12-15 each (Rest 90s) - Superset calves & abs",
            "6. [ARM WRESTLING] Cable Rising Curls: 3 x 10-12 (Rest 90s) - Low pulley strap over index/middle knuckles; lift straight up",
        ],
    },
    "Wednesday": {
        "focus": "Shoulders/Upper + Light Cupping (Pre-Practice)",
        "exercises": [
            "1. Seated Dumbbell Overhead Press: 4 x 6-8 (Rest 2.5m) - Overhead pressing strength",
            "2. Wide-Grip Lat Pulldowns: 3 x 10-12 (Rest 2m) - Controlled lats without straining biceps",
            "3. Pec Deck or Cable Chest Flyes: 3 x 12-15 (Rest 90s) - Chest isolation",
            "4. Dumbbell Lateral Raises: 4 x 12-15 (Rest 90s) - Side delts",
            "5. Cable Rope Tricep Pushdowns + Face Pulls: 3 x 12-15 each (Rest 90s) - Superset triceps & rotator cuff health",
            "6. [ARM WRESTLING] Light Seated Cable Wrist Curls (Cupping): 2 x 20 (Rest 60s) - Very light weight; blood flow only before Thursday practice",
        ],
    },
    "Thursday": {
        "focus": "Club Practice (No Morning Lifting)",
        "exercises": [
            "No morning gym session. Focus on hydration, protein intake, and joint mobility for tonight's table sparring.",
        ],
    },
    "Friday": {
        "focus": "Deadlift/Full Upper + Cupping & Riser",
        "exercises": [
            "1. Conventional or Trap Bar Deadlift: 4 x 4-5 (Rest 3m) - Total-body posterior chain strength",
            "2. Bulgarian Split Squats: 3 x 8 / leg (Rest 2m) - Single-leg strength & balance",
            "3. Single-Arm Dumbbell Row: 3 x 8-10 / arm (Rest 90s) - Heavy lat & grip endurance",
            "4. Weighted Dips or Close-Grip Bench: 3 x 8-10 (Rest 2m) - Pressing lockout strength",
            "5. EZ-Bar Preacher Curls: 3 x 8-10 (Rest 90s) - Stop just short of full lockout at the bottom",
            "6. [ARM WRESTLING] Seated Cable Wrist Curls (Cupping): 3 x 10-12 (Rest 90s) - Let D-handle roll into fingers, then curl wrist tight",
            "7. [ARM WRESTLING] Cable Rising Curls: 3 x 10-12 (Rest 90s) - Strap over top knuckles; keep elbow pinned at 90°",
        ],
    },
}


def get_weather():
    """Fetches today's forecast from Open-Meteo in Fahrenheit."""
    host = "api." + "open-meteo.com"
    path = "/v1/" + "forecast"
    query = (
        "?latitude=45.4222&longitude=-75.6824"
        "&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max"
        "&temperature_unit=fahrenheit"
        "&timezone=America%2FNew_York&forecast_days=1"
    )
    url = f"https://{host}{path}{query}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
            daily = data["daily"]
            high = daily["temperature_2m_max"][0]
            low = daily["temperature_2m_min"][0]
            precip = daily["precipitation_probability_max"][0]
            return f"  High: {high}°F | Low: {low}°F | Precip Chance: {precip}%"
    except Exception as e:
        return f"  Weather unavailable today ({e})"


def get_daily_prep(day_name, has_gym):
    """Returns targeted pre-workout or club practice prep reminders."""
    if has_gym:
        return (
            "  - Pre-Workout (6:15 AM): 16 oz water + fast carbs & protein before lifting.\n"
            "  - Warm-Up (6:30-6:40 AM): Arm circles, band pull-aparts, wrist rotations & 2 ramp-up sets."
        )
    elif day_name == "Thursday":
        return (
            "  - Club Practice Prep: Stay well-hydrated during labs/lectures & hit daily protein.\n"
            "  - Table Focus: Warm up shoulders, wrists, and elbows thoroughly before pulling."
        )
    else:
        return "  - Rest Day: Focus on hydration, mobility, and recovery."


def get_upcoming_deadlines(now, csv_path="deadlines.csv", days_ahead=7):
    """Reads deadlines.csv and returns assignments due within the lookahead window."""
    tz = now.tzinfo
    today = now.date()
    upcoming = []

    try:
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                naive_dt = datetime.strptime(row["Date"], "%b %d, %Y %I:%M %p")
                due_dt = naive_dt.replace(tzinfo=tz)

                # Skip deadlines that have already passed
                if due_dt < now:
                    continue

                days_left = (due_dt.date() - today).days

                if days_left <= days_ahead:
                    if days_left == 0:
                        urgency = "DUE TODAY"
                    elif days_left == 1:
                        urgency = "Due Tomorrow"
                    else:
                        urgency = f"In {days_left} days"

                    time_str = due_dt.strftime("%a, %b %d at %I:%M %p")
                    upcoming.append(
                        (due_dt, f"  - [{urgency}] {row['Course']}: {row['Event']} ({time_str})")
                    )
    except FileNotFoundError:
        return "  No deadlines.csv file found."

    if not upcoming:
        return f"  No assignments due in the next {days_ahead} days!"

    upcoming.sort(key=lambda x: x[0])
    return "\n".join(item[1] for item in upcoming)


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

# Format active reminders
active_reminders = [r["text"] for r in reminders if not r.get("done")]
if active_reminders:
    formatted_reminders = "\n".join(f"  - {text}" for text in active_reminders)
else:
    formatted_reminders = "  None"

# Format upcoming Brightspace deadlines
formatted_deadlines = get_upcoming_deadlines(now, csv_path="deadlines.csv", days_ahead=7)

# Look up today's workout and format it neatly
todays_workout = workouts.get(day)
if todays_workout:
    exercise_list = "\n".join(f"  {ex}" for ex in todays_workout["exercises"])
    formatted_workout = (
        f"TODAY'S WORKOUT FOCUS: {todays_workout['focus']}\n"
        f"{'-' * 45}\n"
        f"{exercise_list}"
    )
else:
    formatted_workout = "TODAY'S WORKOUT FOCUS: Rest Day (No workout scheduled)"

# Gather weather and daily prep notes
has_gym_today = any(val.strip().lower() == "gym" for val in todays_slots.values())
weather_report = get_weather()
daily_prep = get_daily_prep(day, has_gym_today)

# Email setup
email_address = os.environ.get("EMAIL_USER")
app_password = os.environ.get("EMAIL_PASS")

msg = EmailMessage()
msg["Subject"] = f"Morning Briefing: Schedule & Workout ({day})"
msg["From"] = email_address
msg["To"] = email_address
msg.set_content(
    f"Hi! Here is your morning briefing for {day}:\n\n"
    f"WEATHER FORECAST\n"
    f"{'-' * 45}\n"
    f"{weather_report}\n\n"
    f"IMPORTANT REMINDERS\n"
    f"{'-' * 45}\n"
    f"{formatted_reminders}\n\n"
    f"UPCOMING DEADLINES (NEXT 7 DAYS)\n"
    f"{'-' * 45}\n"
    f"{formatted_deadlines}\n\n"
    f"DAILY PREP & NUTRITION\n"
    f"{'-' * 45}\n"
    f"{daily_prep}\n\n"
    f"TODAY'S SCHEDULE\n"
    f"{'-' * 45}\n"
    f"{formatted_schedule}\n\n"
    f"{formatted_workout}\n\n"
    f"Live Dashboard: https://github.io"
    f"Sent at: {now.strftime('%I:%M %p %Z')}"
)

smtp_host = "smtp." + "gmail.com"
with smtplib.SMTP_SSL(smtp_host, 465) as smtp:
    smtp.login(email_address, app_password)
    smtp.send_message(msg)
    print(f"Sent email at: {now.strftime('%Y-%m-%d %I:%M %p %Z')}")
