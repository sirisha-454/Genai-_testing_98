class Bug:
    def __init__(self, bug_id, summary,severity,status):
        self.bug_id = bug_id
        self.summary = summary
        self.severity = severity
        self.status = status
    def display(self):
        print(f"{self.bug_id}|{self.summary} |{self.severity} |{self.status}")
        
    def close(self):
        self.status = "closed"
        print(f"Bug ID: {self.bug_id} |{self.summary} |{self.severity} |{self.status}")
bug1 = Bug(101, "Login button not working", "High", "Open")
bug2 = Bug(102, "Page not loading", "Medium", "Open")
bug3 = Bug(103, "Incorrect error message", "Low", "Open")
bug=[bug1, bug2, bug3]
for b in bug:
        b.display()
        print()
print("Closing Bug ID 102...")
bug2.close()
