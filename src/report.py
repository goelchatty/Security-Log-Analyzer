def generate_report(suspicious_ips, parsed_logs):
    total_logs = len(parsed_logs)

    failed_logins = 0

    for log in parsed_logs:
        if log["status"] == "Failed":
            failed_logins += 1

    print("\n========== SECURITY REPORT ==========")

    print(f"\nTotal Log Entries: {total_logs}")
    print(f"Total Failed Login Attempts: {failed_logins}")

    print("\nSuspicious IP Addresses:")

    if suspicious_ips:
        for ip, count in suspicious_ips.items():
            print(f"- {ip} -> {count} failed attempts")
    else:
        print("No suspicious activity detected.")

    print("\n=====================================")