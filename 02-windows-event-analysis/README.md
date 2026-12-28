# Windows Event Log Investigation

## Project Overview
This project explores Windows Event Viewer and the examination of security-related system events. The objective is to develop practical experience reviewing authentication activity, interpreting event records, and documenting potentially suspicious behavior.

## Objectives
- Understand Windows Security event logs.
- Identify successful and failed login attempts.
- Examine relevant Windows Event IDs.
- Understand authentication activity.
- Practice documenting security-related observations.

## Tools & Technologies
- Windows Event Viewer
- Windows Security Logs
- Microsoft Sysinternals Sysmon (optional)

## Methodology
1. Opened Windows Event Viewer.
2. Navigated to Windows Logs and selected Security.
3. Located relevant authentication events.
4. Examined Event IDs 4624 and 4625.
5. Reviewed timestamps, account information, and available logon details.
6. Documented observations and created an investigation timeline.

## Event IDs Investigated
- 4624 — Successful logon.
- 4625 — Failed logon.
- 4634 — Account logged off.
- 4648 — Logon attempted using explicit credentials.

## Findings & Results
To be completed after reviewing actual Windows event records.

Investigation areas:
- Successful authentication activity.
- Failed authentication activity.
- Event timestamps.
- Account and logon information.

## Skills Demonstrated
- Windows Event Viewer.
- Security log interpretation.
- Authentication monitoring.
- Event ID identification.
- Investigation documentation.

## Lessons Learned
To be completed after the investigation.

## Disclaimer
This project uses an authorized personal Windows environment. Sensitive account and system information will be excluded from published screenshots.


## Investigation Evidence

### Windows Security Logs
![Windows Security Logs](screenshots/event-viewer-security-redacted.png)

### Event ID Filter
![Event ID Filter](screenshots/event-id-filter-redacted.png)

### Successful Logon
![Successful Logon](screenshots/successful-logon-redacted.png)

### Successful Logoff
![Successful Logoff](screenshots/successful-logoff-redacted.png)
