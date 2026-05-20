import re


def parse_logs(logs):
    parsed_logs = []

    pattern = r"(\w+\s+\d+\s+\d+:\d+:\d+).*?(Failed|Accepted) password for (\w+) from ([\d\.]+)"

    for log in logs:
        match = re.search(pattern, log)

        if match:
            parsed_data = {
                "timestamp": match.group(1),
                "status": match.group(2),
                "username": match.group(3),
                "ip_address": match.group(4)
            }

            parsed_logs.append(parsed_data)

    return parsed_logs