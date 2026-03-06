import psutil
from whitelist import SAFE_PROCESSES, HIGH_RISK_PROCESSES
from alert_engine import raise_alert

SUSPICIOUS_RELATIONSHIPS = [
    ("winword.exe", "powershell.exe"),
    ("winword.exe", "cmd.exe"),
    ("excel.exe", "powershell.exe"),
    ("explorer.exe", "cmd.exe"),
    ("chrome.exe", "powershell.exe"),
]

def enumerate_processes():
    process_list = []

    for proc in psutil.process_iter(['pid', 'ppid', 'name', 'exe']):
        try:
            process_list.append(proc.info)
        except:
            pass

    return process_list


def detect_suspicious_relationships(process_list):
    print("\n=== Parent-Child Anomaly Detection ===")

    pid_map = {p['pid']: p for p in process_list}

    for process in process_list:
        parent_pid = process['ppid']
        child_name = process['name']

        if parent_pid in pid_map:
            parent_name = pid_map[parent_pid]['name']

            if (parent_name, child_name) in SUSPICIOUS_RELATIONSHIPS:
                raise_alert(
                    f"Suspicious Process Chain: {parent_name} → {child_name}",
                    severity="High"
                )


def detect_unauthorized_processes(process_list):
    print("\n=== Unauthorized / Suspicious Process Detection ===")

    for process in process_list:
        name = process['name']
        path = process.get('exe')

        if name in HIGH_RISK_PROCESSES:
            raise_alert(
                f"High-Risk Process Running: {name}",
                severity="High"
            )

        if name not in SAFE_PROCESSES and name not in HIGH_RISK_PROCESSES:
            raise_alert(
                f"Unknown Process Detected: {name}",
                severity="Medium"
            )

        if path and ("\\Temp\\" in path or "\\AppData\\" in path):
            raise_alert(
                f"Suspicious Execution Path: {name} running from {path}",
                severity="High"
            )