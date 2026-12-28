
import csv
from collections import Counter

failed_attempts = Counter()
successful_logins = 0
failed_logins = 0

with open("sample_logs.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        result = row["result"].lower()

        if result == "failed":
            failed_attempts[row["source_ip"]] += 1
            failed_logins += 1

        elif result == "success":
            successful_logins += 1

print("SECURITY LOG ANALYSIS")
print("---------------------")
print(f"Successful logins: {successful_logins}")
print(f"Failed logins: {failed_logins}")

print("\nFailed Attempts by IP:")

for ip, count in failed_attempts.most_common():
    print(f"{ip}: {count}")

print("\nInvestigation Summary")

for ip, count in failed_attempts.items():
    if count >= 3:
        print(f"Repeated failed logins detected from {ip}")
