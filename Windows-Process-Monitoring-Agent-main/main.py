from process_monitor import (
    enumerate_processes,
    detect_suspicious_relationships,
    detect_unauthorized_processes
)
from service_audit import audit_services

def main():
    print("Windows Service & Process Monitoring Agent\n")

    processes = enumerate_processes()
    detect_suspicious_relationships(processes)
    detect_unauthorized_processes(processes)
    audit_services()

    print("\nScan Completed.")
    print("Check report.txt for detailed logs.")

if __name__ == "__main__":
    main()