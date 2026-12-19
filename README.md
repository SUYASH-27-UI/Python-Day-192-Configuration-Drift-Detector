# Python-Day-192-Configuration-Drift-Detector
# Python Day 192 – Configuration Drift Detector

## Description
A Python application that compares desired and actual JSON configuration files to identify extra, missing, and modified settings.

## Files
- `drift_detector.py` – Main program
- `desired_config.json` – Expected configuration
- `actual_config.json` – Current configuration
- `drift_report.csv` – Generated comparison report

## Concepts Used
- JSON Parsing
- Recursive Functions
- Dictionary Comparison
- CSV File Handling
- Exception Handling

## Features
- Compares nested configuration settings.
- Detects extra settings.
- Identifies missing settings.
- Finds modified values.
- Generates a CSV drift report.

## How to Run
```bash
python drift_detector.py
```

## Learning Outcome
Learned how to compare nested JSON structures and identify configuration changes automatically.

## Note
This educational tool compares JSON objects. Lists are compared as complete values rather than item by item.
