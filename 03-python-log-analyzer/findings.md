# Python Security Log Analyzer — Findings Report

## 1. Project Overview

This project involved creating a Python program to analyze fictional authentication log data.

The objective was to count successful and failed login attempts, identify repeated failed attempts by source IP address, and produce a basic investigation summary.

## 2. Tools Used

- Python
- Visual Studio Code
- CSV sample data
- Python csv module
- Python collections.Counter

## 3. Methodology

A sample CSV file containing seven fictional authentication records was created.

The Python program used the CSV module to read the records and examine the authentication result associated with each entry.

A Counter collection was used to track failed login attempts by source IP address.

The program then counted successful and failed logins and identified IP addresses with three or more failed attempts.

## 4. Analysis Results

| Measurement | Result |
|---|---:|
| Total records | 7 |
| Successful logins | 2 |
| Failed logins | 5 |
| IP addresses with failed attempts | 2 |
| IP addresses meeting the repeated-failure threshold | 1 |

## 5. Observations

### Successful Authentication

The program identified two successful login records in the sample dataset.

### Failed Authentication

The program identified five failed login records.

The failed attempts were associated with two source IP addresses.

### Repeated Failed Attempts

One source IP address generated four failed login attempts.

Because the program was configured to flag three or more failed attempts, this address appeared in the investigation summary.

A second address generated one failed attempt and did not meet the configured threshold.

## 6. Security Assessment

The program successfully demonstrated basic authentication log analysis and rule-based identification of repeated failed attempts.

Repeated failures can be useful indicators for further investigation, but they do not independently establish malicious activity.

The dataset was fictional and was created for programming practice. No real security incident was investigated.

## 7. Conclusion

This project provided practical experience using Python to read structured log data, count authentication events, group failed attempts by source IP address, and identify activity meeting a defined threshold.

The project reinforced the usefulness of basic scripting for organizing security information and identifying patterns that may warrant additional investigation.

## 8. Limitations

- The dataset contained only seven fictional records.
- The program used a fixed threshold of three failed attempts.
- No time-based correlation or advanced detection logic was implemented.
- The program did not determine whether an IP address was malicious.
- The results are limited to the records included in the sample CSV file.

## 9. Privacy and Data Handling

The dataset contains fictional IP addresses and authentication events. No real user accounts, passwords, or production security logs were used.