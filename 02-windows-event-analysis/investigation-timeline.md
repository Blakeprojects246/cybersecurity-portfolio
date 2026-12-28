# Windows Event Log Investigation — Findings Report

## 1. Investigation Overview

This project involved examining Windows Security logs using Windows Event Viewer. The purpose was to identify and review authentication-related events, including successful logons, logoffs, and explicit credential usage.

The investigation focused on Windows Security Event IDs 4624, 4625, 4634, and 4648.

## 2. Tools Used

- Windows Event Viewer
- Windows Security Logs
- Windows 10/11

## 3. Investigation Scope

The Security log contained approximately 31,831 events when initially reviewed.

A filter was applied to examine Event IDs 4624, 4625, 4634, and 4648. Event Viewer reported 1,274 matching events.

Individual event properties were reviewed to understand the recorded authentication activity.

## 4. Investigation Timeline

| Date and Time | Event ID | Activity | Observation |
|---|---|---|---|
| December 19, 2026, 12:08:20 PM | 4648 | Explicit credentials used | Windows recorded an attempt to use explicitly supplied credentials. The event referenced a local target. |
| December 23, 2026, 1:57:34 AM | 4634 | Logoff | Windows recorded a logoff event with Logon Type 2, associated with an interactive session. |
| December 24, 2026, 12:37:46 AM | 4624 | Successful logon | Windows recorded a successful logon with Logon Type 5, indicating a service logon. The event also showed an elevated token. |
| December 27, 2026 | 4624 | Successful logons | Multiple successful logon events were visible in the filtered Security log. |

## 5. Findings

### 5.1 Successful Logons — Event ID 4624

Multiple Event ID 4624 records were visible in the Security log.

One examined event was recorded on December 24, 2026, at 12:37:46 AM.

The event showed:

- Successful logon recorded by Windows.
- Logon Type 5.
- Elevated Token: Yes.
- Event level: Information.
- Audit Success.

Logon Type 5 represents a service logon. This is different from a standard interactive desktop login.

The presence of an elevated token is a technical detail worth documenting, but it does not independently indicate malicious activity.

### 5.2 Failed Logons — Event ID 4625

Event ID 4625 was included in the investigation filter. However, no individual failed-logon event was available for examination in the records reviewed.

Because no failed-logon event details were obtained, failed authentication activity could not be evaluated during this investigation.

This limitation is documented to ensure that all findings accurately reflect the available evidence.

### 5.3 Logoff Activity — Event ID 4634

An Event ID 4634 record was examined.

The event was recorded on December 23, 2026, at 1:57:34 AM.

The available details showed:

- Event description: An account was logged off.
- Logon Type: 2.
- Event level: Information.
- Audit Success.

Logon Type 2 represents an interactive logon session. Event ID 4634 indicates that the session was logged off or destroyed.

### 5.4 Explicit Credential Usage — Event ID 4648

An Event ID 4648 record was examined.

The event was recorded on December 19, 2026, at 12:08:20 PM.

The event description indicated that a logon was attempted using explicit credentials.

The available event details referenced a local target.

This event is useful because it records when a process attempts to use explicitly supplied credentials. However, the event alone does not establish that the attempt was malicious or that authentication succeeded.

## 6. Security Assessment

The reviewed records demonstrate several types of authentication-related Windows activity:

- Successful service logon activity.
- An interactive session logoff.
- An attempt to use explicitly supplied credentials.
- Multiple successful logon records in the filtered Security log.

The supplied screenshots do not establish malicious activity.

The failed-logon event details were not available in the evidence provided, so failed authentication activity could not be evaluated.

Further investigation and additional event context would be necessary before identifying any activity as suspicious.

## 7. Conclusion

This investigation provided practical experience navigating Windows Event Viewer and examining Windows Security logs.

The review demonstrated how to identify and interpret Event IDs 4624, 4634, and 4648, along with their timestamps and relevant authentication details.

It also reinforced the importance of distinguishing between different logon types and avoiding unsupported conclusions when analyzing security events.

## 8. Limitations

- The investigation was limited to the available Windows Security event records.
- Only selected individual event properties were examined.
- No individual Event ID 4625 details were supplied.
- The available evidence was insufficient to determine whether any activity was malicious.
- Additional context would be required to correlate events into a complete authentication sequence.

## 9. Privacy and Data Handling

Personal account identifiers, computer names, domain information, and other identifying details have been excluded from this public report.

Screenshots intended for publication were redacted to reduce exposure of personal information.
