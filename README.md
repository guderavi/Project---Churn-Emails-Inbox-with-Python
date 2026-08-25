# Project---Churn-Emails-Inbox-with-Python
In this project, you will use Python to access the data from files and process it to achieve certain tasks. You will explore the MBox email dataset, and use Python to count lines, headers, subject lines by emails and domains. Know your way on how to work with data in Python. Python File Handling in Python
# Churn Emails Inbox Analysis with Python

This project analyzes email logs (`D:\vscode\churn-emails-project\mbox-short.txt`) from an open-source project development team. Built using pure Python without relying on heavy external data analysis libraries, it extracts insights such as line counts, subject frequencies, average spam confidence scores, email activity by day of the week, and message volume per sender or domain.

---

## 📌 Project Architecture & Flow

The analysis pipeline processes raw text-based email inbox data using string parsing, iteration, and hash maps (dictionaries).

```text
┌────────────────────────┐
│   Load Raw Email Log   │
│   (mbox-short.txt)     │
└───────────┬────────────┘
            │
            ▼
┌────────────────────────┐
│ Detailed Data Parsing  │
├────────────────────────┤
│ • File Line Count      │
│ • Subject Headers      │
│ • Spam Confidence      │
└───────────┬────────────┘
            │
            ▼
┌────────────────────────┐
│ Pattern Aggregation    │
├────────────────────────┤
│ • Day of Week Trends   │
│ • Emails by Sender     │
│ • Emails by Domain     │
└────────────────────────┘

📂 Repository Structure
churn-emails-project/
├── main.py          # Script containing all core data processing functions
├── mbox-short.txt   # Target email dataset log
└── README.md        # Comprehensive project documentation

🛠️ Requirements & Setup
Python: Version 3.x
IDE: Visual Studio Code (or any standard text editor / terminal)

💻 Core Functions & Logic
1. Count Total Lines
Reads the full raw text content into memory to count total line breaks (\n).
Python
def number_of_lines():
    with open('D:\vscode\churn-emails-project\mbox-short.txt') as fhand:
        inp = fhand.read()
    count = 0
    for c in inp:
        if c == '\n':
            count += 1
    return count

2. Count Subject Lines
Iterates line-by-line to identify and tally message subject headers.

Python
def count_number_of_lines():
    with open('mbox-short.txt') as fhand:
        count = 0
        for line in fhand:
            if line.rstrip().startswith('Subject:'):
                count += 1
    return count

3. Calculate Average Spam Confidence
Parses numerical values from X-DSPAM-Confidence: headers to calculate the mean confidence score across all emails (~0.7507).
Python
def average_spam_confidence():
    with open('mbox-short.txt') as fhand:
        total, count = 0.0, 0
        for line in fhand:
            if line.startswith('X-DSPAM-Confidence:'):
                _, value = line.split(':')
                total += float(value)
                count += 1
    return total / count if count else 0
4. Email Activity by Day of Week
Extracts sent days from From  envelope headers to determine peak messaging days.
Python
def find_email_sent_days():
    day_counts = {}
    with open('mbox-short.txt') as fhand:
        for line in fhand:
            if line.startswith('From '):
                day = line.split()[2]
                day_counts[day] = day_counts.get(day, 0) + 1
    return day_counts

5. Message Count by Sender Email
Aggregates email activity per individual email address.

Python
def count_message_from_email():
    email_dict = {}
    with open('mbox-short.txt') as fhand:
        for line in fhand:
            if line.startswith('From '):
                email = line.split()[1]
                email_dict[email] = email_dict.get(email, 0) + 1
    return email_dict

6. Message Count by Organization Domain
Splits email addresses at @ to evaluate communication frequency grouped by organization domain names.
Python
def count_message_from_domain():
    domain_dict = {}
    with open('mbox-short.txt') as fhand:
        for line in fhand:
            if line.startswith('From '):
                domain = line.split()[1].split('@')[1]
                domain_dict[domain] = domain_dict.get(domain, 0) + 1
    return domain_dict

Sample Output
Running count_message_from_domain() yields domain activity distribution:

Python
{
    'uct.ac.za': 6,
    'media.berkeley.edu': 4,
    'umich.edu': 7,
    'iupui.edu': 8,
    'caret.cam.ac.uk': 1,
    'gmail.com': 1
}






