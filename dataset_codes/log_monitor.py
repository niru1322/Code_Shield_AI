"""Sample log filtering functions."""
class LogMonitor:
    def __init__(self, records):
        self.records = records

    def errors(self):
        result = []
        for record in self.records:
            if "ERROR" in record:
                result.append(record)
        return result
