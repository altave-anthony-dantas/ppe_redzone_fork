
import csv
import os
from datetime import datetime
from typing import List, Dict, Any

class RedZoneAlertsLogger:
    """
    Manages logging of forklift red zone safety alerts to a CSV file.
    """
    def __init__(self, csv_path: str, fieldnames: List[str]):
        """
        Initializes the logger and creates the CSV file if it doesn't exist.

        Args:
            csv_path (str): The path to the CSV file where alerts will be logged.
            fieldnames (List[str]): A list of column headers for the CSV file.
        """
        self.csv_path = csv_path
        self.fieldnames = fieldnames
        if not os.path.exists(self.csv_path):
            with open(self.csv_path, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=self.fieldnames)
                writer.writeheader()

    def log_alert(self, alert_data: Dict[str, Any]) -> None:
        """
        Logs a single alert event to the CSV file.

        Args:
            alert_data (Dict[str, Any]): A dictionary containing alert details.
                                        Must match the fieldnames defined.
        """
        alert_data["timestamp"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        with open(self.csv_path, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=self.fieldnames)
            writer.writerow(alert_data)