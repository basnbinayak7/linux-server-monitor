# linux-server-monitor

A Python-based system monitoring tool that tracks CPU, RAM, disk usage, network statistics, and system uptime. It generates JSON reports and logs system health warnings when resource usage exceeds configured thresholds.

## Features

- CPU usage monitoring
- RAM usage monitoring
- Disk usage monitoring
- Network statistics
- System uptime monitoring
- Threshold-based alerts
- Automatic JSON report generation
- Logging system events
- Cross-platform support (Windows and Linux)

## Technologies Used

- Python
- psutil
- JSON
- Logging

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/linux-server-monitor.git
cd linux-server-monitor
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```powershell
.venv\Scripts\activate
```

Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the monitoring tool:

```bash
python monitor.py
```

The program displays system resource usage and generates a JSON report in the reports directory.

## Alert Thresholds

| Resource | Threshold |
|---|---:|
| CPU | 80% |
| RAM | 80% |
| Disk | 85% |

Thresholds can be modified inside `monitor.py`.

## Project Structure

```text
linux-server-monitor/
├── monitor.py
├── requirements.txt
├── README.md
├── .gitignore
├── reports/
└── logs/
```

## Future Improvements

- Live monitoring dashboard
- Email notifications
- Graphical resource usage charts
- Remote server monitoring
- Cloud deployment
- Automated monitoring using scheduled tasks

## Disclaimer

This project is developed for educational purposes and demonstrates basic system monitoring and Python automation.
