# SentinelLog - Security Log Analyzer

A Python-based cybersecurity log analyzer that parses SSH authentication logs, detects suspicious login activity, and generates automated security reports.

## Features

- SSH authentication log parsing
- Regex-based event extraction
- Brute-force attack detection
- Suspicious IP identification
- Threshold-based analysis
- Automated security reporting
- Modular architecture

## Tech Stack

- Python
- Regex (`re`)
- Counter (`collections.Counter`)

## Project Structure

```text
Sentinellog/
│
├── logs/
│   └── sample.log
│
├── src/
│   ├── main.py
│   ├── parser.py
│   ├── detector.py
│   └── report.py
│
├── README.md
└── .gitignore
```

## How It Works

1. Reads SSH authentication logs
2. Extracts structured data using regex
3. Detects repeated failed login attempts
4. Identifies suspicious IP addresses
5. Generates a summarized security report

## Example Output

```text
========== SECURITY REPORT ==========

Total Log Entries: 20
Total Failed Login Attempts: 16

Suspicious IP Addresses:
- 203.0.113.10 -> 4 failed attempts
- 198.51.100.8 -> 3 failed attempts
- 45.67.89.12 -> 3 failed attempts
- 185.220.101.4 -> 3 failed attempts

=====================================
```

## Concepts Used

- Log parsing
- Regex pattern matching
- Threshold-based detection
- Frequency analysis
- Modular Python architecture
- Cybersecurity event analysis