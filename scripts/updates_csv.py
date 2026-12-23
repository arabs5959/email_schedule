import csv
import re
import pdfplumber

pdf_filename = "scripts/brightspace_calendar.pdf"
csv_filename = "deadlines.csv"


full_text = ""
with pdfplumber.open(pdf_filename) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"

lines = [line.strip() for line in full_text.split("\n") if line.strip()]

event_pattern = re.compile(
    r"^(.*?)\s+-\s+(Due|Available|Availability Ends)\s+([A-Z][a-z]{2}\s+\d{1,2},\s+\d{4}\s+\d{1,2}:\d{2}\s+[AP]M)$"
)

events = []

for i, line in enumerate(lines):
    match = event_pattern.match(line)
    if match:
        title = match.group(1).strip()
        status = match.group(2).strip()
        due_date = match.group(3).strip()
        
        # Skip lecture notes/solutions that become "Available"
        if status == "Available":
            continue
            
        # Extract just the course code (e.g., "SED1115") from the next line
        course = "General"
        if i + 1 < len(lines):
            raw_course = re.sub(r"^[○☐]\s*", "", lines[i + 1]).strip()
            course_match = re.match(r"^([A-Z]{3}\d{4})", raw_course)
            course = course_match.group(1) if course_match else raw_course
            
        events.append([due_date, course, title])

with open(csv_filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Date", "Course", "Event"])
    writer.writerows(events)

print(f"Saved {len(events)} deadlines to {csv_filename}. Ready to push to GitHub!")
