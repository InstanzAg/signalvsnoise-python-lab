from datetime import datetime




def get_case_timeline(events, case_id):
    case_events = []
    for event in events:
        if event["case_id"] == case_id:
            case_events.append(event)
    case_events.sort(key=lambda event: datetime.strptime(event["occurred_on"], "%Y-%m-%d"))
    return case_events


if __name__ == "__main__":
    
    events = [
    {"id" : 1, "case_id" : "A", "occurred_on" : "2026-11-25", "description" : "Temporary entrance announced"},
    {"id" : 2, "case_id" : "B", "occurred_on" : "2026-11-24", "description" : "Streetlight failure reported"},
    {"id" : 3, "case_id" : "A", "occurred_on" : "2026-11-28", "description" : 	"Temporary entrance opened"},
    {"id" : 4, "case_id" : "B", "occurred_on" : "2026-11-27", "description" : 	"Streetlight repaired"},
    {"id" : 5, "case_id" : "A", "occurred_on" : "2026-11-23", "description" : "Main entrance blocked"}
]
    
    print(get_case_timeline(events,"A"))