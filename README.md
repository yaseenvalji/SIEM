# LogSentinel

A Python-based log analysis application for detecting suspicious activity in system and web server logs. Built for CySecure Solutions Ltd.

## Overview

LogSentinel is a lightweight, zero-dependency log analysis tool designed to ingest logs from multiple sources, parse and normalise them, detect suspicious patterns, and generate comprehensive anomaly reports. The application focuses on identifying security threats including repeated failed login attempts, access from blacklisted IP addresses, and access occurring outside business hours.

## Features

- **Multi-Source Log Ingestion**: Handles logs from web servers and system sources
- **Format Support**: Accepts plain text (.log, .txt) and JSON formatted logs
- **Log Parsing & Normalisation**: Extracts and standardises key fields (timestamps, IP addresses, event types, user identifiers)
- **Suspicious Activity Detection**: 
  - Repeated failed login attempts
  - Access from blacklisted IP addresses
  - Access outside business hours
- **Configurable Rules**: Detection rules configured via JSON configuration file
- **Alert Generation**: Generates timestamped summary reports with detailed anomaly information
- **Comprehensive Testing**: 17 unit tests covering all core modules

## Project Structure

```
pcscw2/
├── src/
│   ├── __init__.py
│   ├── main.py                 # Application entry point
│   ├── log_ingestion.py        # Log file reading and ingestion
│   ├── parser.py               # Log parsing and normalisation
│   ├── detector.py             # Suspicious activity detection
│   └── alerter.py              # Report generation
├── tests/
│   ├── __init__.py
│   ├── test_log_ingestion.py   # Log ingestion tests
│   ├── test_parser.py          # Parser tests
│   ├── test_detector.py        # Detection logic tests
│   └── test_alerter.py         # Alert generation tests
├── config/
│   └── detection_rules.json    # Configurable detection rules
├── sample_logs/
│   ├── web_server.log          # Sample Apache/Nginx logs
│   └── system.log              # Sample system logs
├── logs/                       # Output directory for generated reports
├── README.md
└── .gitignore
```

## Installation

### Prerequisites

- Python 3.6 or higher
- No external dependencies (uses Python standard library only)

### Setup

1. Clone the repository:
```bash
git clone https://git-lab.cyber.warwick.ac.uk/c5730729/pcscw2.git
cd pcscw2
```

2. (Optional) Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. No additional packages to install

## Usage

### Running the Application

Execute the main application:
```bash
python3 src/main.py
```

The application will:
1. Ingest logs from configured sample log files
2. Parse and normalise log entries
3. Detect suspicious activities based on configured rules
4. Display a summary of findings in the console
5. Generate a timestamped report file in the `logs/` directory

### Example Output

```
LogSentinel - Log Analysis Tool
==================================================
Ingested 11 entries from sample_logs/web_server.log
Ingested 9 entries from sample_logs/system.log

Total logs ingested: 20
Total logs parsed: 20
Total anomalies detected: 16

================================================================================
ANOMALY DETECTION SUMMARY
================================================================================

Summary:
  - Repeated Failed Login: 8
  - Access from Blacklisted IP: 2
  - Out of Business Hours Access: 6

================================================================================

1. Repeated Failed Login
   Reason: Failed login attempt detected
   Source File: sample_logs/web_server.log
   Timestamp: 25/Jan/2025:10:16:45
   ...

Report generated: logs/anomaly_summary_2026-01-05_18-37-07.txt
```

## Testing

### Run All Tests

```bash
python3 -m unittest discover tests/
```

This runs all 17 unit tests across all modules.

### Run Specific Test Module

```bash
python3 -m unittest tests.test_log_ingestion
python3 -m unittest tests.test_parser
python3 -m unittest tests.test_detector
python3 -m unittest tests.test_alerter
```

### Test Coverage

- **test_log_ingestion.py**: Tests log file reading and ingestion
  - Plain text file ingestion
  - JSON file ingestion
  - Unsupported format handling
  - File not found handling
  - Log clearing functionality

- **test_parser.py**: Tests parsing and normalisation
  - Web server log parsing
  - JSON log parsing
  - Unknown format handling
  - Parsed log retrieval

- **test_detector.py**: Tests anomaly detection
  - Failed login detection
  - Blacklisted IP detection
  - Out-of-hours access detection
  - No anomalies scenario
  - Dynamic blacklist configuration

- **test_alerter.py**: Tests alert and report generation
  - Report generation with anomalies
  - Empty anomaly handling
  - Report file format validation

## Configuration

### Detection Rules

Edit `config/detection_rules.json` to customise detection behaviour:

```json
{
    "failed_login_threshold": 5,
    "failed_login_window": 300,
    "blacklisted_ips": [
        "192.168.1.100",
        "10.0.0.50",
        "203.0.113.45"
    ],
    "business_hours": {
        "start": 9,
        "end": 17
    }
}
```

**Configuration Fields:**

- `failed_login_threshold`: Number of failed login attempts to trigger alert (default: 5)
- `failed_login_window`: Time window in seconds for counting failed attempts (default: 300)
- `blacklisted_ips`: List of IP addresses to block
- `business_hours.start`: Business day start hour (0-23, default: 9)
- `business_hours.end`: Business day end hour (0-23, default: 17)

## Architecture

### Module Overview

**log_ingestion.py**
- Handles reading log files from disk
- Supports multiple file formats (.log, .txt, .json)
- Extracts raw log entries with source file tracking

**parser.py**
- Parses raw log lines using regex patterns
- Normalises logs into consistent internal format
- Extracts key fields: timestamp, IP address, event type, user ID
- Handles multiple log formats (web server, system, auth)

**detector.py**
- Implements rule-based detection logic
- Checks for failed login patterns
- Identifies blacklisted IP access
- Detects out-of-business hours activity
- Loads and applies configurable rules

**alerter.py**
- Generates timestamped summary reports
- Groups anomalies by type with counts
- Outputs detailed anomaly information
- Creates files in `logs/` directory with format: `anomaly_summary_YYYY-MM-DD_HH-MM-SS.txt`

**main.py**
- Orchestrates the full pipeline
- Coordinates ingestion → parsing → detection → reporting
- Handles file paths and error conditions

## Log Format Support

### Plain Text Logs

Supports Apache/Nginx style logs:
```
192.168.1.101 - - [25/Jan/2025:10:15:32 +0000] "GET /index.html HTTP/1.1" 200 1234
```

And system logs:
```
Jan 25 10:15:32 server sshd[5234]: Authentication failed for user admin from 192.168.1.101
```

### JSON Logs

Accepts JSON arrays or objects with flexible field names:
```json
[
    {
        "timestamp": "2025-01-25 10:15:32",
        "ip_address": "192.168.1.1",
        "event_type": "login",
        "user": "admin"
    }
]
```

## Detection Rules

### Repeated Failed Login Attempts

Detects multiple failed authentication attempts from the same source. Uses configurable thresholds to identify brute-force attacks.

**Detection Logic**: Checks for keywords like "failed", "denied", "error", "invalid" in log entries along with HTTP status codes 401/403.

### Access from Blacklisted IPs

Blocks requests from IP addresses configured in the blacklist.

**Configuration**: Add IPs to `blacklisted_ips` array in `detection_rules.json`.

### Out-of-Business Hours Access

Identifies access occurring outside configured business hours.

**Configuration**: Set `business_hours.start` and `business_hours.end` in `detection_rules.json` (24-hour format).

## Sample Data

The `sample_logs/` directory contains realistic sample log files for testing:

- **web_server.log**: 11 Apache/Nginx style log entries
- **system.log**: 9 system log entries

These demonstrate various scenarios including failed logins, blacklisted IP access, and out-of-hours activity.

## Output

### Console Output

Real-time summary showing:
- Number of logs ingested from each source
- Total logs parsed
- Total anomalies detected
- Detailed list of anomalies with sources and reasons

### Report Files

Generated in `logs/` directory with format: `anomaly_summary_YYYY-MM-DD_HH-MM-SS.txt`

Contains:
- Report generation timestamp
- Summary counts by anomaly type
- Detailed anomaly list with full context (source file, timestamp, event type, IP address, user ID)
