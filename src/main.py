from parser import parse_logs
from detector import detect_suspicious_ips
from report import generate_report


def read_logs(file_path):
    try:
        with open(file_path, "r") as file:
            logs = file.readlines()
            return logs

    except FileNotFoundError:
        print("Error: Log file not found.")
        return []

    except Exception as e:
        print(f"Unexpected error: {e}")
        return []


def main():

    log_file = "logs/sample.log"

    logs = read_logs(log_file)

    parsed_logs = parse_logs(logs)

    suspicious_ips = detect_suspicious_ips(parsed_logs)

    generate_report(suspicious_ips, parsed_logs)


if __name__ == "__main__":
    main()