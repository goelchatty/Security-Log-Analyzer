from collections import Counter


def detect_suspicious_ips(parsed_logs):
    failed_ips = []

    for log in parsed_logs:
        if log["status"] == "Failed":
            failed_ips.append(log["ip_address"])

    ip_counter = Counter(failed_ips)

    suspicious_ips = {}

    for ip, count in ip_counter.items():
        if count >= 3:
            suspicious_ips[ip] = count

    return suspicious_ips