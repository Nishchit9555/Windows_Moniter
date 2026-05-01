from config import WHITELIST, SUSPICIOUS_RELATIONS, SUSPICIOUS_PATHS

def detect_suspicious_processes(processes):
    alerts = []

    for proc in processes:
        name = proc.get("name", "").lower()
        path = str(proc.get("exe", "")).lower()

        # Unknown process
        if name not in WHITELIST:
            alerts.append(f"[!] Unknown process detected: {name}")

        # Suspicious path
        for sp in SUSPICIOUS_PATHS:
            if sp in path:
                alerts.append(f"[!] Suspicious path: {name} running from {path}")

    return alerts


def detect_parent_child(processes):
    alerts = []

    pid_map = {p['pid']: p for p in processes}

    for proc in processes:
        parent = pid_map.get(proc['ppid'])
        if parent:
            pair = (parent['name'].lower(), proc['name'].lower())

            if pair in SUSPICIOUS_RELATIONS:
                alerts.append(
                    f"[!] Suspicious chain: {parent['name']} → {proc['name']}"
                )

    return alerts


def detect_suspicious_services(services):
    alerts = []

    for service in services:
        path = str(service['path']).lower()

        if any(x in path for x in ["temp", "appdata"]):
            alerts.append(
                f"[!] Suspicious service: {service['name']} → {service['path']}"
            )

    return alerts