import time
from plyer import notification

# Add your reminders here (24-hour format)
reminders = [
    ("08:00", "Take your morning medicine 💊"),
    ("13:00", "Drink water and stretch 💧"),
    ("18:00", "Exercise time! Walk or yoga 🧘"),
    ("21:00", "Take your night medicine 🌙")
]

sent_today = set()

while True:
    current_time = time.strftime("%H:%M")
    today = time.strftime("%Y-%m-%d")

    for reminder_time, message in reminders:
        key = (today, reminder_time)

        if current_time == reminder_time and key not in sent_today:
            notification.notify(
                title="Health Bot",
                message=message,
                timeout=10
            )
            print(f"Reminder sent: {message}")
            sent_today.add(key)

    time.sleep(5)