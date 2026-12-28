# Project 3 — Python Security Log Analyzer

## Overview

This project demonstrates the use of Python to analyze structured authentication log data.

The program reads a CSV file, counts successful and failed login attempts, groups failed attempts by source IP address, and identifies repeated failures using a configurable threshold.

## Objectives

- Read structured CSV log files.
- Count successful authentication events.
- Count failed authentication events.
- Group failed attempts by source IP address.
- Identify repeated failed login attempts.
- Generate a basic investigation summary.

## Tools Used

- Python
- Visual Studio Code
- CSV
- Python csv module
- Python collections.Counter

## How It Works

1. The program opens the sample CSV file.
2. Each record is examined.
3. Successful and failed logins are counted.
4. Failed attempts are grouped by source IP address.
5. Addresses with three or more failed attempts are identified.
6. A summary is printed in the terminal.

## Sample Results

- Successful logins: 2
- Failed logins: 5
- Repeated failed attempts identified: 1 source IP address

## Running the Program

Open a terminal in the project directory and execute:

`python log_analyzer.py`

## Project Files

- `log_analyzer.py` — Python analysis script.
- `sample_logs.csv` — Fictional authentication records.
- `sample_output.txt` — Example program output.
- `findings.md` — Investigation findings.
- `screenshots/` — Screenshots documenting development and execution.

## Skills Demonstrated

- Python scripting.
- CSV file processing.
- Basic data analysis.
- Authentication log review.
- Counting and grouping events.
- Rule-based identification of repeated failures.
- Technical documentation.

## Limitations

This project uses a small fictional dataset and a basic detection threshold. It does not establish malicious activity or replace a full security monitoring solution.

## Disclaimer

This project was created for educational purposes using fictional security log data.


## Development and Investigation Evidence

### 1. Python Environment
![Python Environment](screenshots/python-environment.png)

### 2. Project Folder
![Python Project Folder](screenshots/python-project-folder.png)

### 3. Sample Security Log Data
![Sample Log Data](screenshots/sample-log-data.png)

### 4. Python Analyzer Script
![Python Script](screenshots/python-script.png)

### 5. Program Output
![Program Output](screenshots/program-output.png)
