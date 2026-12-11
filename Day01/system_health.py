import psutil

# Resource usage thresholds (%)
THRESHOLDS = {
    "CPU": 85.0,
    "Memory": 85.0,
    "Disk": 75.0,
}

def collect_metrics():
    return {
        "CPU": psutil.cpu_percent(interval=1),
        "Memory": psutil.virtual_memory().percent,
        "Disk": psutil.disk_usage("/").percent,
    }

def evaluate(name, value, threshold):
    if value > threshold:
        return f"HIGH (exceeds {threshold:.0f}% limit)", False
    return "OK", True

def main():
    try:
        metrics = collect_metrics()
    except Exception as exc:
        print(f"Error: Unable to retrieve system metrics ({exc})")
        return

    print("--- System Health Check ---")
    all_healthy = True
    for name, value in metrics.items():
        status, healthy = evaluate(name, value, THRESHOLDS[name])
        all_healthy = all_healthy and healthy
        print(f"{name:<7} | {value:5.1f}% | {status}")

    print("-" * 27)
    print("Status:", "All systems normal" if all_healthy else "Action required: High resource usage detected")

if __name__ == "__main__":
    main()
