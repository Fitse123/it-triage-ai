import pandas as pd
import random
from datetime import datetime, timedelta

ticket_data = [
    ("VPN connection dropping frequently", "High"),
    ("Unable to access shared drive", "High"),
    ("Server is down, nobody can access", "High"),
    ("System crash during critical operation", "High"),
    ("Website is completely down", "High"),
    ("Email not syncing on phone", "Medium"),
    ("Laptop battery not charging", "Medium"),
    ("Software installation failing", "Medium"),
    ("Can't connect to Wi-Fi", "Medium"),
    ("Network latency is too high", "Medium"),
    ("Keyboard keys are sticking", "Medium"),
    ("Monitor display flickering", "Medium"),
    ("Microsoft Office crashing", "Medium"),
    ("USB port not recognized", "Medium"),
    ("Printer is out of paper", "Low"),
    ("Password expired, need reset", "Low"),
    ("How to change printer paper?", "Low"),
    ("Requesting new mouse for desk", "Low"),
    ("Question about software feature", "Low"),
]

departments = ["Engineering", "Sales", "HR", "Finance", "Marketing", "Operations"]
statuses = ["Open", "In Progress", "Resolved", "Closed"]

tickets = []
start_date = datetime(2026, 1, 1)

for i in range(500):
    issue, priority = random.choice(ticket_data)
    ticket = {
        "Ticket_ID": f"TICKET-{i+1:04d}",
        "Date": (start_date + timedelta(days=random.randint(0, 60))).strftime("%Y-%m-%d"),
        "Issue_Description": issue,
        "Department": random.choice(departments),
        "Status": random.choice(statuses),
        "Resolution_Time_Hours": round(random.uniform(0.5, 24), 1),
        "Priority": priority,
    }
    tickets.append(ticket)

df = pd.DataFrame(tickets)
df.to_csv("it_tickets_raw.csv", index=False)
print(f"✅ Generated {len(df)} IT tickets")
print(f"📊 Priority distribution:\n{df['Priority'].value_counts()}")