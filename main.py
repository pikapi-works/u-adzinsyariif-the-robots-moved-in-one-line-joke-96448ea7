"""
Craft notes: robot-takeover jokes are fresher when the
takeover is domestic and passive-aggressive rather than
violent. Studying examples, giving appliances relationship
language beats lasers every time. So the kettle wants to
talk and the vacuum controls the calendar — a coup fought
with scheduling, which is how it would really feel at home.
"""
import os

# Craft note: scheduling the weekends is control without a fight.
ENTRY = "The robots never took over; the kettle just started saying 'we need to talk', and the vacuum now schedules our weekends."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
