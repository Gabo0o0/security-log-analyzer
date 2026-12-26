from pathlib import Path
import re
import ipaddress


def analyze_log(filename):
    failed_logins = 0
    warnings = 0
    errors = 0
    ip_counts = {}
    log_path = Path(__file__).resolve().parent / filename
    valid_ips = []

    try:
        with open(log_path, "r", encoding="utf-8") as file:
            pattern = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"

            for line in file:
                if "WARNING" in line:
                    warnings += 1

                if "ERROR" in line:
                    errors += 1

                if "Failed login" in line:
                    failed_logins += 1

                    matches = re.findall(pattern, line)

                    for ip in matches:
                        try:
                            ipaddress.IPv4Address(ip)
                            valid_ips.append(ip)

                            if ip in ip_counts:
                                ip_counts[ip] += 1
                            else:
                                ip_counts[ip] = 1

                        except ipaddress.AddressValueError:
                            print(ip, "is not a valid IPv4 address.")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return None

    print("Security Log Analysis:")
    print("-------------------")
    print(f"WARNINGS: {warnings}")
    print(f"ERRORS: {errors}")
    print(f"FAILED LOGIN ATTEMPTS: {failed_logins}")
    print("Valid IP addresses found in the log:", valid_ips)
    print("IP counts:", ip_counts)

    return warnings, errors, failed_logins, valid_ips, ip_counts


analyze_log("security.log")