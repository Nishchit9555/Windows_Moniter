from datetime import datetime

def generate_report(alerts):
    try:
        filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

        with open(filename, "w",encoding="utf-8") as f:
            f.write("=== Detection Report ===\n\n")

            if not alerts:
                f.write("No threats detected.\n")
            else:
                for alert in alerts:
                    f.write(alert + "\n")

        print(f"[+] Report saved: {filename}")

    except Exception as e:
        print("[!] Error generating report:", e)