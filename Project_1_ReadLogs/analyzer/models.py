
class LogEntry:
    def __init__(self , line_number , message):
        self.line_number = line_number
        self.message = message

    def format_line(self):
        return f"Line {self.line_number} : {self.message}"

class ErrorEntery(LogEntry):
    def format_line(self):
        return f"[X] Line {self.line_number} : {self.message}"
        
class WarningEntery(LogEntry):
    def format_line(self):
        return f"[!] Line {self.line_number} : {self.message}"