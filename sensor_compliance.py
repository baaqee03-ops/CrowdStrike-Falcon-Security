
import csv

def analyze_coverage(filename):
    with open(filename, newline="", encoding="utf-8") as file:
        endpoints = list(csv.DictReader(file))

    total = len(endpoints)

    installed = [
        endpoint for endpoint in endpoints
        if endpoint["sensor_installed"] == "Yes"
    ]

    reporting = [
        endpoint for endpoint in installed
        if endpoint["sensor_status"] == "Online"
    ]

    coverage = len(installed) / total * 100 if total else 0
    reporting_rate = len(reporting) / total * 100 if total else 0

    print("--- Falcon Sensor Compliance Report ---")
    print(f"Total endpoints: {total}")
    print(f"Sensors installed: {len(installed)}")
    print(f"Sensors reporting: {len(reporting)}")
    print(f"Installation coverage: {coverage:.1f}%")
    print(f"Reporting coverage: {reporting_rate:.1f}%")

    print("\nEndpoints requiring review:")

    for endpoint in endpoints:
        if endpoint["sensor_installed"] != "Yes":
            print(f"{endpoint['hostname']}: Missing sensor")
        elif endpoint["sensor_status"] != "Online":
            print(f"{endpoint['hostname']}: Not reporting")

if __name__ == "__main__":
    analyze_coverage("sample_endpoints.csv")
