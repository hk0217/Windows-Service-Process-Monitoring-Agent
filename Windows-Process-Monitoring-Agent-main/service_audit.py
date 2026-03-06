import wmi
from alert_engine import raise_alert

def audit_services():
    print("\n=== Startup Service Audit ===")

    c = wmi.WMI()

    for service in c.Win32_Service():
        name = service.Name
        path = service.PathName
        start_mode = service.StartMode

        if start_mode == "Auto":
            print(f"Service: {name} | Start Mode: {start_mode}")

        if path and ("Temp" in path or "AppData" in path):
            raise_alert(
                f"Suspicious Service Path: {name} → {path}",
                severity="High"
            )