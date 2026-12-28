# Network Traffic Analysis — Investigation Findings

## 1. Investigation Overview

This investigation used Wireshark to capture and examine network traffic generated during normal computer activity.

The objective was to identify common network protocols, review DNS requests and responses, and examine TCP connection behavior.

## 2. Capture Summary

- **Tool:** Wireshark 5.0.1
- **Network interface:** Ethernet
- **Total packets captured:** 30,368
- **DNS-filtered packets displayed:** 96
- **TCP SYN-filtered packets displayed:** 16
- **Operating environment:** Windows

The capture contained DNS, TCP, QUIC, and TLS traffic.

## 3. DNS Analysis

### Objective

Examine DNS requests and responses to understand how devices resolve domain names into network addresses.

### Methodology

The Wireshark display filter `dns` was applied to isolate DNS traffic.

### Observations

The capture showed DNS query and response activity generated during normal browsing.

The DNS traffic included:

- Standard DNS queries.
- DNS responses associated with requested domains.
- A record and HTTPS record activity.
- Communication between a local device and its configured DNS server.

Specific IP addresses, device identifiers, and browsing domains have been omitted to protect privacy.

### Findings

The captured traffic demonstrated how DNS requests are generated during normal browsing activity. DNS responses provide information used to resolve domain names and support connections to external services.

## 4. TCP Analysis

### Objective

Examine TCP connection activity and identify connection behavior using packet flags and port information.

### Methodology

The following Wireshark display filter was applied:

`tcp.flags.syn == 1`

This filter displays TCP packets where the SYN flag is set, including initial SYN packets and SYN/ACK responses.

### Observations

The filtered capture displayed 16 packets.

The traffic showed:

- Communication between the local device and external network destinations.
- Outbound connections using destination port 443.
- Temporary source ports used by the local device.
- TCP SYN packets initiating connection attempts.
- TCP SYN/ACK packets appearing as responses.

Specific source and destination IP addresses have been omitted.

### Findings

The TCP traffic demonstrated connection initiation and response behavior.

The use of SYN and SYN/ACK flags provided an opportunity to examine TCP connection establishment. Destination port 443 was also observed, which is commonly associated with HTTPS traffic.

The screenshots provide evidence of connection attempts and responses but do not establish the success of every individual connection.

## 5. Additional Protocol Observations

The broader packet capture also displayed QUIC and TLS traffic.

These protocols are commonly associated with modern encrypted network communications.

TLS application data was visible in the capture, but its encrypted contents were not interpreted as readable website information.

Specific external IP addresses and browsing domains have been excluded from this report.

## 6. Investigation Conclusion

This investigation provided practical experience using Wireshark to capture and examine network communications.

The analysis identified DNS query and response activity, examined TCP connection flags, and reviewed traffic associated with destination port 443.

The broader capture also provided exposure to QUIC and TLS traffic.

The investigation reinforced my understanding of:

- TCP/IP communications.
- DNS resolution.
- TCP connection establishment.
- Network protocol identification.
- Basic packet inspection and analysis.

No confirmed malicious activity was established from the evidence reviewed. Additional investigation and supporting evidence would be necessary before classifying any traffic as suspicious.

## 7. Skills Demonstrated

- Wireshark packet capture and analysis.
- DNS query and response inspection.
- TCP connection analysis.
- TCP SYN and SYN/ACK flag identification.
- Port and protocol identification.
- Basic analysis of encrypted network traffic.
- Technical documentation and reporting.

## 8. Investigation Limitations

This investigation represents a limited capture of network activity during a specific period.

The available screenshots do not provide enough information to determine the complete purpose of every external connection, establish the identity of every remote host, or confirm whether a security incident occurred.

The findings are limited to the packets and details visible in the reviewed screenshots.

## 9. Supporting Evidence

Supporting screenshots are stored in the `screenshots` directory:

- `packet-capture.png` — Overview of captured network activity.
- `dns-analysis.png` — DNS query and response activity.
- `tcp-analysis.png` — TCP SYN and SYN/ACK traffic.
- `wireshark-interface.png` — Wireshark interface and available capture interfaces.

**Privacy Note:** Network identifiers, device information, and specific browsing domains have been excluded from the publicly shared report and should also be redacted from screenshots before publication.
