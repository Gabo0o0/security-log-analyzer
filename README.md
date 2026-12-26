**Security Log Analyzer**

A beginner-friendly Python project that analyzes security logs and extracts useful information about login activity, warnings, errors, and addresses.

**Features**
- counts WARNING entries
- counts ERROR entries
- Detects FAILED login attemmpts
- Extracts IPv4 looking addresses using REGEX
- Validates extracted addresses using ipaddress module
- Counts how often each valid IP address appears in failed login entries
- Handles missing log files with a clear ERROR message

**Tools used**
- Python
- RE (REGEX)
- ipaddress
- pathlib
- Dictionaries and lists
- Exception handling


**Requirements**
- Python 3

**How to run**
1. Clone or download this repository.
2. Open the folder in your terminal
3. Run:
         python analyzer.py
The analyzer will read security.log, process its entries and print a summary.

**Example log entries**
2026-12-20 09:17:10 WARNING Failed login attempt
2026-12-20 10:30:15 WARNING Failed login attempt from 192.0.2.10
2026-12-20 10:31:20 WARNING Failed login attempt from 198.51.100.23
2026-12-26 16:00:00 WARNING Failed login attempt from 192.0.2.10

**Example analysis**
The program reports:
- Total warnings
- Total errors
- Total failed login attempts
- Valid IPv4 addresses
- Number of the types the warning came from a specific IP.


**What i learned and what you can too**
This project was built as a hands on python and cybersecurity exercise. it helped me:
- Reading files and processing them line by line
- Using loops and conditional statements
- Handling exceptions
- Extracting text with re
- Validating addresses
- Working with lists and also dictionaries
- Making my first small but useful python project

**Limitations**
This is an educational log analysis tool, not a production security monitoring system. It uses simple text matching and does not yet detect attack patterns, correlate events across systems or generate actual automated alerts and warnings,

**Disclaimer**
Use this project with sample logs or logs you are authorized to analyze. Avoid publishing real logs that contain personal information, credentials, internal IP details or other sensitive data.
