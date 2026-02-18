print("Problem 1")
employees = {"Ravi": 92, "Anita": 88, "Kiran": 92, "Suresh": 85}
max_score = max(employees.values())
top_performers = [name for name, score in employees.items() if score == max_score]
print(f"Top Performers Eligible for Bonus: {', '.join(sorted(top_performers))} (Score: {max_score})")
print()

print("Problem 2")
search_query = "Buy mobile phone buy phone online"
from collections import Counter
words = search_query.lower().split()
keyword_count = Counter(words)
result = {word: count for word, count in keyword_count.items() if count > 1}
print(result)
print()

print("Problem 3")
sensor_readings = [3, 4, 7, 8, 10, 12, 5]
valid_readings = [(index, value) for index, value in enumerate(sensor_readings) if value % 2 == 0]
print(f"Valid Sensor Readings (Hour, Value): {valid_readings}")
print()

print("Problem 4")
emails = ["ravi@gmail.com", "anita@yahoo.com", "kiran@gmail.com", "suresh@gmail.com", "meena@yahoo.com"]
domains = [email.split('@')[1] for email in emails]
domain_count = Counter(domains)
total = len(emails)
for domain, count in domain_count.items():
    print(f"{domain}: {count/total*100:.0f}%")
print()

print("Problem 5")
sales = [1200, 1500, 900, 2200, 1400, 3000]
average = sum(sales) / len(sales)
spikes = [(i+1, sale) for i, sale in enumerate(sales) if sale > average * 1.3]
for day, sale in spikes:
    print(f"Day {day}: {sale}")
print()

print("Problem 6")
user_ids = ["user1", "user2", "user1", "user3", "user1", "user3"]
id_count = Counter(user_ids)
duplicates = {uid: count for uid, count in id_count.items() if count > 1}
for uid, count in duplicates.items():
    print(f"{uid} -> {count} times")
