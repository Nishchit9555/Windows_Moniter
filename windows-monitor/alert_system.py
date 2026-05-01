def generate_alerts(*args):
    all_alerts = []

    for alert_group in args:
        all_alerts.extend(alert_group)

    return all_alerts