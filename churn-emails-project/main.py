# Read and display the first 15 lines of the dataset
with open("mbox-short.txt", "r") as file:
    for i in range(15):
        print(file.readline(), end="")

        filename = "mbox-short.txt"
email_counts = {}

with open(filename, "r") as handle:
    for line in handle:
        # Look for lines starting with 'From ' (note the space)
        if line.startswith("From "):
            words = line.split()
            email = words[1]
            email_counts[email] = email_counts.get(email, 0) + 1

# Print email occurrences
for email, count in email_counts.items():
    print(f"{email}: {count}")

def number_of_lines():
    fhand = open('/mbox-short.txt')
    inp = fhand.read()
    fhand.close()
    
    count = 0
    for c in inp:
        if c == '\n':
            count += 1
            
    return count

def count_number_of_lines():
    with open('mbox-short.txt') as fhand:
        count = 0
        for line in fhand:
            line = line.rstrip()
            if line.startswith('Subject:'):
                count += 1
    return count

def average_spam_confidence():
    with open('mbox-short.txt') as fhand:
        total = 0.0
        count = 0
        for line in fhand:
            if line.startswith('X-DSPAM-Confidence:'):
                var, value = line.split(':')
                total += float(value)
                count += 1
                
    return total / count
def find_email_sent_days():
    day_counts = {}
    with open('mbox-short.txt') as fhand:
        for line in fhand:
            # Look only for lines starting with 'From ' (with trailing space)
            if line.startswith('From '):
                words = line.split()
                day = words[2]  # The 3rd word contains the day of the week
                day_counts[day] = day_counts.get(day, 0) + 1
    return day_counts

def count_message_from_email():
    email_dict = {}
    with open('mbox-short.txt') as fhand:
        for line in fhand:
            # Look specifically for lines starting with 'From ' (with trailing space)
            if line.startswith('From '):
                words = line.split()
                email = words[1]  # Extract the sender's email address
                email_dict[email] = email_dict.get(email, 0) + 1
                
    return email_dict

def count_message_from_domain():
    domain_dict = {}
    with open('mbox-short.txt') as fhand:
        for line in fhand:
            # Select lines starting with 'From ' (with trailing space)
            if line.startswith('From '):
                words = line.split()
                email = words[1]
                # Split email at '@' to extract domain name
                domain = email.split('@')[1]
                domain_dict[domain] = domain_dict.get(domain, 0) + 1
                
    return domain_dict




