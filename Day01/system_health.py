import psutil



# giving limitation 

Thershold = {
    "CPU": 85.0,
    "Memory": 85.0,
    "Disk": 75.0,
}

# collecting all metric from computer
def collect_metrics():
    return {
        "CPU": psutil.cpu_percent(interval=1),
        "Memory": psutil.virtual_memory().percent,
        "Disk": psutil.disk_usage("/").percent,
    }
def evaluate(name, value, threshold):
    if value > threshold:
        return f"WARNING (above {threshold:.0f}%)", False
    return "Healthy", True

def main():
    try:
        metrics = collect_metrics()
    except Exception as exc:  # psutil can fail on odd platforms/permissions
        print("Could not read system metrics:", exc)
        return

    print("=== System Health Report ===")
    all_healthy = True
    for name, value in metrics.items():
        status, healthy = evaluate(name, value, Thershold[name])
        all_healthy = all_healthy and healthy
        print(f"{name:7}: {value:5.1f}%  -> {status}")

    print("Overall:", "Healthy" if all_healthy else "NEEDS ATTENTION")


if __name__ == "__main__":
    main()