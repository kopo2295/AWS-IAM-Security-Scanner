import json
import csv
from pathlib import Path

class ReportManager:
    def __init__(self, output_path="reports/findings", report_format="json"):
         self.output_path = Path(output_path)
         self.report_format = report_format.lower()


    def _save_findings(self, findings):
        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        if self.report_format == "json":
            self._save_json(findings)
        elif self.report_format == "csv":
            self._save_csv(findings)
        else:
            raise ValueError(f"Unsupported report format: {self.report_format}")

    def _save_json(self, findings):
        file_path = self.output_path.with_suffix(".json")
        with open(file_path, "w", newline='') as f:
            json.dump(findings, f, indent=2)
        print(f"[+] JSON report saved to {file_path}")


    def _save_csv(self, findings):
        if not findings:
            print("[!] No findings to save as csv.")
            return

        file_path = self.output_path.with_suffix(".csv")
        file_path.parent.mkdir(parents=True, exist_ok=True)


        keys = findings[0].keys() #assumes findings are list of dicts

        with open(file_path, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(findings)
        print(f"[+]CSV report saved to {file_path}")
