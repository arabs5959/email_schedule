Daily Briefing & Workout Dashboard (home_page_4_me)

Personal web dashboard and automated email briefing system that sends daily weather, campus schedules, active reminders, upcoming Brightspace deadlines, and workout routines.
• Live Dashboard: https://arabs5959.github.io/home_page_4_me/
• External Scheduler: cron-job.org

Repository Structure

Show Code
Download diagram SVG

1. Updating Schedule & Reminders (Via Website)

The live dashboard connects directly to this repository using the GitHub REST API (api.github.com) to read and overwrite data.json.
1. Open https://arabs5959.github.io/home_page_4_me/.
2. Enter your GitHub Personal Access Token (PAT) in the token input field on the page (requires repo permissions to commit changes).
3. Edit any time slot in Class & Daily Schedule or add/check off items in Important Reminders.
4. Click Save Changes to GitHub.
5. Wait ~30–60 seconds for GitHub to commit the updated data.json. Future emails will automatically pull the new schedule and reminders.
(Note: If your PAT ever expires, generate a new Classic Token in GitHub under Settings → Developer settings → Personal access tokens and paste the new token into the website.)

2. Updating Brightspace Deadlines (Monthly)

At the start of each month, export your Brightspace calendar to update deadlines.csv (which send_email.py checks for anything due within the next 7 days).
1. Download the Calendar PDF:
	• Go to Brightspace Calendar → Print/Export for the month → Save the PDF as brightspace_calendar.pdf inside your local scripts/ folder.
2. Generate deadlines.csv:
	• Open a terminal in your main home_page_4_me folder and run:powershell
py scripts/updates_csv.py
Use code with caution.
	• (First-time setup on a new PC only: run py -m pip install pdfplumber)
	• This overwrites deadlines.csv in the root folder with all Due and Availability Ends events.
3. Push to GitHub:powershell
git add deadlines.csv
git commit -m "Update monthly deadlines"
git push
Use code with caution.
(Do not commit or push the raw .pdf file.)

3. Automated Email Schedule & Adding More Cron Jobs

Emails are triggered automatically at 6:30 AM and 4:00 PM (America/New_York) using cron-job.org to dispatch the GitHub Actions workflow (.github/workflows/schedule.yml), which runs send_email.py.

How to Add a New Email Time (Cron Job)

1. Log in to cron-job.org and click Create cronjob.
2. Title & Schedule: Give it a name (e.g., Afternoon Briefing), set the timezone to America/New_York, and choose your desired days and time.
3. URL:text
https://api.github.com/repos/arabs5959/home_page_4_me/actions/workflows/schedule.yml/dispatches
Use code with caution.
4. Request Method: Change from GET to POST.
5. Headers (Advanced tab): Add these two headers:
	• Authorization: Bearer YOUR_GITHUB_PAT
	• Accept: application/vnd.github+json
6. Request Body (Advanced tab): Paste this exact JSON (no extra blank lines):json
{"ref":"main"}
Use code with caution.
7. Click Create (or Test run to verify it triggers in your repository's Actions tab).

Required GitHub Repository Secrets

If email sending ever fails in GitHub Actions, verify these two secrets exist under Settings → Secrets and variables → Actions:
• EMAIL_USER: Your Gmail address
• EMAIL_PASS: Your 16-character Google App Password

4. Minor Edits (Workouts & Weather)

• Workouts & Prep Notes: Open send_email.py and edit the workouts dictionary or get_daily_prep() function directly.
• Weather Location: Uses the free Open-Meteo API (no API key required) configured for Ottawa coordinates (45.4222, -75.6824).
