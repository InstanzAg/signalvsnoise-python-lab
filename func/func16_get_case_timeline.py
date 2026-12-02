from datetime import datetime




def get_case_timeline(events, case_id):
    chosen_event_chronologically = []
    for event in events:
        if event["case_id"] == case_id:
            chosen_event_chronologically.append(event)
    chosen_event_chronologically.sort(key=lambda event: datetime.strptime(event["occurred_on"], "%Y-%m-%d"))
    return chosen_event_chronologically


if __name__ == "__main__":
    
    events = [
    {"id" : 1, "case_id" : "A", "occurred_on" : "2026-11-25", "description" : "Temporary entrance announced"},
    {"id" : 2, "case_id" : "B", "occurred_on" : "2026-11-24", "description" : "Streetlight failure reported"},
    {"id" : 3, "case_id" : "A", "occurred_on" : "2026-11-28", "description" : 	"Temporary entrance opened"},
    {"id" : 4, "case_id" : "B", "occurred_on" : "2026-11-27", "description" : 	"Streetlight repaired"},
    {"id" : 5, "case_id" : "A", "occurred_on" : "2026-11-23", "description" : "Main entrance blocked"}
]
    
    print(get_case_timeline(events,"A"))