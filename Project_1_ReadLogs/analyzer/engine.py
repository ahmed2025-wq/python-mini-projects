from logging import WARNING
from tkinter import E
from analyzer.models import ErrorEntery , WarningEntery
from analyzer.decorators import measure_time

class LogAnalyzer:
    def __init__(self):
        self._counts = {"INFO":0 , "WARNING":0 , "ERROR":0 }
        self._entries = []

    @measure_time
    def parse_file(self , file_path):
        self._counts = {"INFO":0 , "WARNING":0 , "ERROR":0 }
        self._entries = [] 

        with open(file_path , "r") as file:
            for line_num , line in enumerate(file,start=1):
                clean_line = line.strip()
                if not clean_line:
                     continue
                elif "ERROR" in clean_line:
                    self._counts["ERROR"] += 1
                    self._entries.append(ErrorEntery(line_num,clean_line))
                elif "WARNING" in clean_line:
                    self._counts["WARNING"] += 1
                    self._entries.append(WarningEntery(line_num,clean_line))
                elif "INFO" in clean_line:
                    self._counts["INFO"] += 1

    def get_summary(self):
        return self._counts, self._entries

    def export_report(self, output_path="report.txt"):
        with open(output_path, "w") as file:
            file.write("--- Log Analysis Report ---\n")
            file.write(f"INFO:    {self._counts['INFO']}\n")
            file.write(f"WARNING: {self._counts['WARNING']}\n")
            file.write(f"ERROR:   {self._counts['ERROR']}\n\n")
            for entry in self._entries:
                 file.write(entry.format_line() + "\n")
        print(f"Report saved to {output_path}")
        