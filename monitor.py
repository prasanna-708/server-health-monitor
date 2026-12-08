
import psutil
import platform
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="logs/health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def get_server_health():

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    print("\n===== SERVER HEALTH REPORT =====")
    print("Hostname:", platform.node())
    print("CPU Usage:", cpu, "%")
    print("Memory Usage:", memory, "%")
    print("Disk Usage:", disk, "%")

    # CPU Alert
    if cpu > 80:
        logging.warning(f"High CPU Usage: {cpu}%")
        print("ALERT: High CPU Usage!")
    else:
        logging.info(f"CPU Normal: {cpu}%")
        print("CPU Status: Normal")

    # Memory Alert
    if memory > 80:
        logging.warning(f"High Memory Usage: {memory}%")
        print("ALERT: High Memory Usage!")
    else:
        logging.info(f"Memory Normal: {memory}%")
        print("Memory Status: Normal")

    # Disk Alert
    if disk > 80:
        logging.warning(f"High Disk Usage: {disk}%")
        print("ALERT: High Disk Usage!")
    else:
        logging.info(f"Disk Normal: {disk}%")
        print("Disk Status: Normal")


if __name__ == "__main__":
    get_server_health()
