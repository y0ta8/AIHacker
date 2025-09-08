import re
import csv
import json
from pathlib import Path

class GobusterParser:
    def __init__(self, input_path, dashboard_csv_path=None, dashboard_json_path=None):
        self.input_path = Path(input_path)
        self.dashboard_csv_path = Path(dashboard_csv_path) if dashboard_csv_path else self.input_path.parent / "gobuster_clean.csv"
        self.dashboard_json_path = Path(dashboard_json_path) if dashboard_json_path else self.input_path.parent / "gobuster_clean.json"
        self.results = []

    def parse(self):
        """
        Parse the Gobuster output file into structured dictionary entries.
        Supports paths, status codes, optional redirects, and sizes.
        """
        pattern = re.compile(
            r"^(?P<path>/\S+).*?\(Status: (?P<status>\d+)\)"
            r"(?:\s+\[\-\> (?P<redirect>\S+)\])?"
            r".*?\[Size: (?P<size>\d+)\]"
        )
        with self.input_path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                match = pattern.match(line)
                if match:
                    self.results.append(match.groupdict())
        return self.results

    def save_csv(self):
        """
        Save parsed results to a CSV file for dashboard integration.
        """
        if not self.results:
            print("[-] No results to save. Did you run parse()?")
            return

        with self.dashboard_csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["path", "status", "redirect", "size"])
            writer.writeheader()
            writer.writerows(self.results)

        print(f"[+] CSV saved to {self.dashboard_csv_path}")

    def save_json(self):
        """
        Save parsed results to a JSON file for dashboard integration.
        """
        if not self.results:
            print("[-] No results to save. Did you run parse()?")
            return

        with self.dashboard_json_path.open("w", encoding="utf-8") as f:
            json.dump(self.results, f, indent=4)

        print(f"[+] JSON saved to {self.dashboard_json_path}")


if __name__ == "__main__":
    parser = GobusterParser(r"C:\Users\HP\Desktop\AiHacker\report\gobuster_result.txt")
    parser.parse()
    parser.save_csv()
    parser.save_json()

