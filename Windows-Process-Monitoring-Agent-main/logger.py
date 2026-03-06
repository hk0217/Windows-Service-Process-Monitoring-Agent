from datetime import datetime

def log_event(message):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("report.txt", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")
        f.flush()