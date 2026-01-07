from datetime import datetime

class TimelineBuilder:
    def __init__(self, events):
        """
        events: List of dicts with 'date' and 'description'
        """
        self.events = sorted(events, key=lambda x: x['date'])

    def check_chronology(self):
        """
        Checks if events are in chronological order (redundant if sorted, 
        but useful for checking logic gaps or impossible sequences).
        """
        issues = []
        for i in range(len(self.events) - 1):
            curr = self.events[i]
            next_event = self.events[i+1]
            
            if curr['date'] > next_event['date']:
                issues.append(f"Time travel detected: {curr['description']} ({curr['date']}) happens after {next_event['description']} ({next_event['date']})")
                
        return issues

    def build_timeline_string(self):
        timeline_str = ""
        for event in self.events:
            timeline_str += f"{event['date'].strftime('%Y-%m-%d %H:%M')}: {event['description']}\n"
        return timeline_str
