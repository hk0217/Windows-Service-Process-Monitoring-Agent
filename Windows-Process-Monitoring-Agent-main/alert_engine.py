from logger import log_event

def raise_alert(message, severity="Medium"):
    formatted_alert = f"[{severity}] {message}"

    if severity == "High":
        print("🚨", formatted_alert)
    elif severity == "Medium":
        print("⚠", formatted_alert)
    else:
        print("ℹ", formatted_alert)

    log_event(formatted_alert)