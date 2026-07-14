# Libraries
import datetime
import platform
import subprocess
import time
import webbrowser


# Function to ping a device
def ping_device(host, timeout_sec=2):
    system = platform.system().lower()
    if system == "windows":
        command = ["ping", "-n", "1", "-w", str(timeout_sec * 1000), host]
    else:
        command = ["ping", "-c", "1", "-W", str(timeout_sec), host]

    result = subprocess.run(
        command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )
    return result.returncode == 0


# Alert message URLs (Replace 'YOUR_API_KEY' with your actual CallMeBot API key)
# Note: Do not commit your real API key to public repositories.
API_KEY = "YOUR_API_KEY"
BASE_URL = f"https://api.callmebot.com/telegram/group.php?apikey={API_KEY}&text="

url_power_outage = BASE_URL + "Power outage detected"
url_generator1_failure = BASE_URL + "Generator 1 failure"
url_generator2_failure = BASE_URL + "Generator 2 failure"
url_device1_failure = BASE_URL + "Device 1 failure"
url_device2_failure = BASE_URL + "Device 2 failure"
url_device3_failure = BASE_URL + "Device 3 failure"
url_device4_failure = BASE_URL + "Device 4 failure"


# Device IP List (Replace with your local network IPs, e.g., 192.168.1.X)
IP_DEV1 = "192.168.1.10"  # Ex: Device 1 (Generator 1)
IP_DEV2 = "192.168.1.11"  # Ex: Device 2 (Generator 1)
IP_DEV3 = "192.168.1.20"  # Ex: Device 3 (Generator 2)
IP_DEV4 = "192.168.1.21"  # Ex: Device 4 (Generator 2)


# Loop condition
monitoring = True

try:
    while monitoring:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"Monitoring started at {current_time}")

        # Execute ping - True if online, False if offline
        ping1 = ping_device(IP_DEV1)
        ping2 = ping_device(IP_DEV2)
        ping3 = ping_device(IP_DEV3)
        ping4 = ping_device(IP_DEV4)

        # 1. Everything is working
        if ping1 and ping2 and ping3 and ping4:
            None  # No action required

        # 2. Power Outage (all devices offline)
        elif not (ping1 or ping2 or ping3 or ping4):
            webbrowser.open(url_power_outage)

        # 3. Generator 1 Block Failure (Dev 1 and Dev 2 offline together)
        elif not (ping1 or ping2):
            webbrowser.open(url_generator1_failure)
            if not ping3:
                webbrowser.open(url_device3_failure)
            if not ping4:
                webbrowser.open(url_device4_failure)

        # 4. Generator 2 Block Failure (Dev 3 and Dev 4 offline together)
        elif not (ping3 or ping4):
            webbrowser.open(url_generator2_failure)
            if not ping1:
                webbrowser.open(url_device1_failure)
            if not ping2:
                webbrowser.open(url_device2_failure)

        # 5. Individual/Isolated failures
        else:
            if not ping1:
                webbrowser.open(url_device1_failure)
            if not ping2:
                webbrowser.open(url_device2_failure)
            if not ping3:
                webbrowser.open(url_device3_failure)
            if not ping4:
                webbrowser.open(url_device4_failure)

        # Wait 30 seconds before running the next loop iteration
        print("Waiting 30 seconds for the next check...\n")
        time.sleep(30)

# Stop program execution (Ctrl+C)
except KeyboardInterrupt:
    print("Monitoring stopped by user. Shutting down the program.")
