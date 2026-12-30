#system health monitor: checks CPU, memory, disk and ping, and logs problems.
import logging 
import os 
import platform 
import subprocess 
import time 
import psutil

HOST = '8.8.8.8'   #ping 
LIMIT =85       #warning beyond this %
INTERVAL= 10    #between the checks 

logging.basiConfig(
    format = "%(asctime)s %(levelname)s %(message)s",
    level=logging.INFO,
    handlers=[logging.FileHandler("health.log"), logging.StreamHandler()],
)

def ping(host):
    """Return true if the hostanswers one ping."""
    windows= platform.system() == "Windows"
    command=["ping", "-n" if windows else "-c", "1", host]
    try:
        result= subprocess.run(command, capture_output=True, timeout=5)
    except (subprocess.timeExpired, FileNotFoundError):
        return False
    return result.returncode == 0

def check():
    disk_path = os.bath.abspath(os.sep)   
    readings = {
        "CPU": psutil.cpu_percent (interval=1),
        "Memory": psutil.virtual_memory().percent,
        "Disk" : psutil.disk_usage(disk_path).percent,

    }

    for name, value in readings.items():
        level =logging.WARNING if value > LIMIT else logging.INFO
        logging.log(level, %s usage: %.1f%%, name, value)

    if ping(HOST):
        logging.info("Ping to %s: OK", HOST)
    else:
        logging.error("ping to %s: FAILED",HOST)


if __name__ == "__main__":
    try:
        while True:
            check()
            time.sleep(INTERVAL)
    except KeyboardInterrupt:
        print("stopped")



