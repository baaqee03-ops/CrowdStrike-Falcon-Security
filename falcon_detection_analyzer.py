
import json
from collections import Counter

SEVERITY_RANK = {
    "Critical": 4,
    "High": 3,
    "Medium": 2,
    "Low": 1
}

def analyze_detections(detections):
    open_detections = []

    for detection in detections:
        if detection["severity"] not in SEVERITY_RANK:
            raise ValueError("Unsupported severity")

        if detection["status"] == "Open":
            open_detections.append(detection)

    open_detections.sort(
        key=lambda item: SEVERITY_RANK[item["severity"]],
        reverse=True
    )

    return open_detections

if __name__ == "__main__":
    with open("sample_detections.json", encoding="utf-8") as file:
        detections = json.load(file)

    findings = analyze_detections(detections)

    print("--- Falcon Detection Report ---")

    for finding in findings:
        print(
            f"{finding['detection_id']} | "
            f"{finding['hostname']} | "
            f"{finding['severity']} | "
            f"{finding['description']}"
        )

    summary = Counter(
        finding["severity"] for finding in findings
    )

    print("\nSeverity Summary")

    for severity, count in summary.items():
        print(f"{severity}: {count}")

    print(f"Total open detections: {len(findings)}")
