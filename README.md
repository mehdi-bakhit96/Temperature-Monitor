# Temperature Monitoring System

A modular, object-oriented Python tool designed for logging, validating, and monitoring environmental temperature data. The system categorizes readings into 5 status levels and records the history in a structured, Excel-compatible CSV format.

## Features

- **Object-Oriented Design (OOP):** Configurable temperature ranges, validation logic, and logging are encapsulated within a clean `TemperatureMonitor` class.
- **5-Tier Alert System:** Dynamically evaluates and tags temperature data into one of the following states:
  - `CRITICAL_HIGH`
  - `WARNING_HIGH`
  - `NORMAL`
  - `WARNING_LOW`
  - `CRITICAL_LOW`
- **Data Validation:** Rejects faulty sensor readings (out of realistic physical limits) before committing them to the file.
- **RTL-Friendly and Excel-Compatible:** Utilizes UTF-8 BOM encoding (`utf-8-sig`) to ensure names, locations, and descriptions render correctly in Excel and other data readers.

## Project Structure
```text
temperature-monitor/
├── temp_monitor.py         # Main application script
├── README.md               # Project documentation
└── requirements.txt        # Python dependency file

## Getting Started

### Prerequisites

- Python 3.8 or higher. No external libraries are required (uses standard library modules: `csv`, `logging`, `datetime`, `os`).

### Installation

1. Clone the repository:
   
```bash
   git clone https://github.com/mehdi-bakhit96/Temperature-Monitor.git
   cd Temperature-Monitor

2. Run the application:

```bash
   python temp_monitor.py

   Configuration
You can customize the threshold limits when instantiating the class:

python

monitor = TemperatureMonitor(

csv_filepath=“custom_log.csv”,

min_valid_temp=-50.0, # Minimum physical limit

max_valid_temp=100.0, # Maximum physical limit

warning_low=18.0, # Lower warning limit

warning_high=28.0, # Upper warning limit

critical_low=10.0, # Lower critical limit

critical_high=40.0 # Upper critical limit

)

Sample Outputs
Terminal Console
text

2026-08-24 00:50:06 [INFO] CSV file created: office_temp_log.csv

2026-08-24 00:50:06 [INFO] [NORMAL] Server Room: 24.50C - Temperature is within the safe range.

2026-08-24 00:50:06 [WARNING] [WARNING_HIGH] Server Room: 29.00C - Alert: High temperature detected (>= 28.0C)

2026-08-24 00:50:06 [ERROR] [CRITICAL_LOW] Cold Room: 4.20C - Danger! Temperature is extremely low (<= 10.0C)

2026-08-24 00:50:06 [ERROR] [CRITICAL_HIGH] Outdoor Yard: 45.10C - Danger! Temperature is extremely high (>= 40.0C)

2026-08-24 00:50:06 [WARNING] Invalid temperature for ‘Lab Room B’: 95.00C is outside valid range (-40.0 to 80.0).

2026-08-24 00:50:06 [WARNING] [WARNING_LOW] Office A: 17.50C - Alert: Low temperature detected (<= 18.0C)

Log File (office_temp_log.csv)
csv

Timestamp,Location,Temperature ©,Status,Message

2026-08-24 00:50:06,Server Room,24.5,NORMAL,Temperature is within the safe range.

2026-08-24 00:50:06,Server Room,29.0,WARNING_HIGH,Alert: High temperature detected (>= 28.0C)

2026-08-24 00:50:06,Cold Room,4.2,CRITICAL_LOW,Danger! Temperature is extremely low (<= 10.0C)

2026-08-24 00:50:06,Outdoor Yard,45.1,CRITICAL_HIGH,Danger! Temperature is extremely high (>= 40.0C)

2026-08-24 00:50:06,Office A,17.5,WARNING_LOW,Alert: Low temperature detected (<= 18.0C)

License
This project is licensed under the MIT License.
