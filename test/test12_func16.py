from func.func16_get_case_timeline import get_case_timeline

events = [
    {"id" : 1, "case_id" : "A", "occurred_on" : "2026-11-25", "description" : "Temporary entrance announced"},
    {"id" : 2, "case_id" : "B", "occurred_on" : "2026-11-24", "description" : "Streetlight failure reported"},
    {"id" : 3, "case_id" : "A", "occurred_on" : "2026-11-28", "description" : 	"Temporary entrance opened"},
    {"id" : 4, "case_id" : "B", "occurred_on" : "2026-11-27", "description" : 	"Streetlight repaired"},
    {"id" : 5, "case_id" : "A", "occurred_on" : "2026-11-23", "description" : "Main entrance blocked"}
]

actual = get_case_timeline(events,"A")
expected = [
    {'id': 5, 'case_id': 'A', 'occurred_on': '2026-11-23', 'description': 'Main entrance blocked'},
    {'id': 1, 'case_id': 'A', 'occurred_on': '2026-11-25', 'description': 'Temporary entrance announced'},
    {'id': 3, 'case_id': 'A', 'occurred_on': '2026-11-28', 'description': 'Temporary entrance opened'}]
assert actual == expected


actual = get_case_timeline(events,"C")
expected = []
assert actual == expected


actual = [event["id"] for event in events]
expected = [1,2,3,4,5]
assert actual == expected