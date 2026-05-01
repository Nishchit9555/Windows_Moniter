from process_monitor import get_all_processes
from service_audit import get_services
from detector import (
    detect_suspicious_processes,
    detect_parent_child,
    detect_suspicious_services
)
from alert_system import generate_alerts
from reporter import generate_report


def main():
    print("[*] Collecting processes...")
    processes = get_all_processes()

    print("[*] Collecting services...")
    services = get_services()

    print("[*] Running detection...")

    proc_alerts = detect_suspicious_processes(processes)
    relation_alerts = detect_parent_child(processes)
    service_alerts = detect_suspicious_services(services)

    all_alerts = generate_alerts(
        proc_alerts,
        relation_alerts,
        service_alerts
    )

    print("\n=== ALERTS ===")
    for alert in all_alerts:
        print(alert)

    generate_report(all_alerts)


if __name__ == "__main__":
    main()