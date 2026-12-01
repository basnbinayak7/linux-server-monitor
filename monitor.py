import psutil
import platform
import time
import json
import logging
from datetime import datetime
from pathlib import Path

# ---------------- CONFIGURATION ----------------

CPU_THRESHOLD = 80
RAM_THRESHOLD = 80
DISK_THRESHOLD = 85

REPORT_DIR = Path("reports")
LOG_DIR = Path("logs")

REPORT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

# ---------------- LOGGING ----------------

logging.basicConfig(
    filename=LOG_DIR / "monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- SYSTEM INFORMATION ----------------

def get_system_info():
    return {
        "system": platform.system(),
        "computer": platform.node(),
        "platform": platform.platform(),
        "python_version": platform.python_version()
    }

# ---------------- RESOURCE MONITORING ----------------

def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


def get_memory_usage():
    memory = psutil.virtual_memory()

    return {
        "total_gb": round(memory.total / (1024 ** 3), 2),
        "used_gb": round(memory.used / (1024 ** 3), 2),
        "available_gb": round(memory.available / (1024 ** 3), 2),
        "percentage": memory.percent
    }


def get_disk_usage():
    disk = psutil.disk_usage("/")

    return {
        "total_gb": round(disk.total / (1024 ** 3), 2),
        "used_gb": round(disk.used / (1024 ** 3), 2),
        "free_gb": round(disk.free / (1024 ** 3), 2),
        "percentage": disk.percent
    }


def get_network_usage():
    network = psutil.net_io_counters()

    return {
        "bytes_sent_mb": round(network.bytes_sent / (1024 ** 2), 2),
        "bytes_received_mb": round(network.bytes_recv / (1024 ** 2), 2)
    }


def get_uptime():
    boot_time = psutil.boot_time()
    uptime_seconds = time.time() - boot_time

    hours = int(uptime_seconds // 3600)
    minutes = int((uptime_seconds % 3600) // 60)

    return f"{hours} hours, {minutes} minutes"


# ---------------- ALERT SYSTEM ----------------

def check_alerts(cpu, memory, disk):

    alerts = []

    if cpu > CPU_THRESHOLD:
        alerts.append(f"HIGH CPU USAGE: {cpu}%")

    if memory["percentage"] > RAM_THRESHOLD:
        alerts.append(
            f"HIGH RAM USAGE: {memory['percentage']}%"
        )

    if disk["percentage"] > DISK_THRESHOLD:
        alerts.append(
            f"HIGH DISK USAGE: {disk['percentage']}%"
        )

    for alert in alerts:
        print(f"[WARNING] {alert}")
        logging.warning(alert)

    if not alerts:
        print("[OK] System resources are within limits.")

    return alerts


# ---------------- REPORT GENERATION ----------------

def generate_report():

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cpu = get_cpu_usage()
    memory = get_memory_usage()
    disk = get_disk_usage()
    network = get_network_usage()
    uptime = get_uptime()

    alerts = check_alerts(cpu, memory, disk)

    report = {
        "timestamp": timestamp,
        "system_info": get_system_info(),
        "cpu_usage_percent": cpu,
        "memory": memory,
        "disk": disk,
        "network": network,
        "uptime": uptime,
        "alerts": alerts
    }

    # Save JSON report
    filename = datetime.now().strftime("report_%Y%m%d_%H%M%S.json")

    report_path = REPORT_DIR / filename

    with open(report_path, "w") as file:
        json.dump(report, file, indent=4)

    logging.info("System monitoring report generated.")

    return report


# ---------------- DISPLAY DASHBOARD ----------------

def display_report(report):

    print("\n" + "=" * 45)
    print("       LINUX SERVER MONITORING TOOL")
    print("=" * 45)

    print(f"Time       : {report['timestamp']}")
    print(f"Computer   : {report['system_info']['computer']}")
    print(f"OS         : {report['system_info']['system']}")
    print(f"Uptime     : {report['uptime']}")

    print("\n--- CPU ---")
    print(f"Usage      : {report['cpu_usage_percent']}%")

    print("\n--- MEMORY ---")
    print(f"Total      : {report['memory']['total_gb']} GB")
    print(f"Used       : {report['memory']['used_gb']} GB")
    print(f"Available  : {report['memory']['available_gb']} GB")
    print(f"Usage      : {report['memory']['percentage']}%")

    print("\n--- DISK ---")
    print(f"Total      : {report['disk']['total_gb']} GB")
    print(f"Used       : {report['disk']['used_gb']} GB")
    print(f"Free       : {report['disk']['free_gb']} GB")
    print(f"Usage      : {report['disk']['percentage']}%")

    print("\n--- NETWORK ---")
    print(f"Sent       : {report['network']['bytes_sent_mb']} MB")
    print(f"Received   : {report['network']['bytes_received_mb']} MB")

    print("\n--- ALERTS ---")

    if report["alerts"]:
        for alert in report["alerts"]:
            print(f"[WARNING] {alert}")
    else:
        print("No alerts. System is healthy.")

    print("\nReport saved inside the reports folder.")
    print("=" * 45)


# ---------------- MAIN PROGRAM ----------------

def main():

    print("Starting System Monitoring Tool...")

    report = generate_report()

    display_report(report)


if __name__ == "__main__":
    main()