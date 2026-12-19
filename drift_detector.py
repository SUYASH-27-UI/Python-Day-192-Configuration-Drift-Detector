
import json
import csv

DESIRED_FILE = "desired_config.json"
ACTUAL_FILE = "actual_config.json"
REPORT_FILE = "drift_report.csv"


def compare_configs(desired, actual, path=""):
    differences = []

    if isinstance(desired, dict) and isinstance(actual, dict):
        all_keys = sorted(set(desired) | set(actual))

        for key in all_keys:
            current_path = f"{path}.{key}" if path else key

            if key not in desired:
                differences.append([
                    current_path, "", actual[key], "EXTRA"
                ])

            elif key not in actual:
                differences.append([
                    current_path, desired[key], "", "MISSING"
                ])

            else:
                differences.extend(
                    compare_configs(
                        desired[key],
                        actual[key],
                        current_path
                    )
                )

    elif desired != actual:
        differences.append([
            path, desired, actual, "MODIFIED"
        ])

    return differences


def main():
    try:
        with open(DESIRED_FILE, "r") as file:
            desired = json.load(file)

        with open(ACTUAL_FILE, "r") as file:
            actual = json.load(file)

        if not isinstance(desired, dict) or not isinstance(actual, dict):
            print("Both JSON files must contain objects.")
            return

        differences = compare_configs(desired, actual)

        with open(REPORT_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Configuration Path",
                "Expected Value",
                "Actual Value",
                "Status"
            ])
            writer.writerows(differences)

        counts = {
            "EXTRA": 0,
            "MISSING": 0,
            "MODIFIED": 0
        }

        print("\n===== CONFIGURATION DRIFT REPORT =====")

        for path, expected, current, status in differences:
            counts[status] += 1
            print(f"{path}: {status}")
            print(f"  Expected: {expected}")
            print(f"  Actual  : {current}")

        print("\nTotal Differences:", len(differences))
        print("Extra Settings   :", counts["EXTRA"])
        print("Missing Settings :", counts["MISSING"])
        print("Modified Settings:", counts["MODIFIED"])

        if not differences:
            print("Configuration is fully synchronized.")

        print("\nReport saved:", REPORT_FILE)

    except FileNotFoundError as error:
        print("File not found:", error.filename)

    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")


if __name__ == "__main__":
    main()
