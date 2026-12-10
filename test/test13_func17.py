from func.func17_get_sources_for_claim import get_sources_for_claim

sources = [
    {"id": 10, "title": "Entrance announcement"},
    {"id": 20, "title": "Photo of the open entrance"},
    {"id": 30, "title": "Observation note"},
]


opening_claim = {"text": "The entrance was open.", "source_ids": [20, 30]}

actual = get_sources_for_claim(opening_claim, sources)
expected = [
    {"id": 20, "title": "Photo of the open entrance"},
    {"id": 30, "title": "Observation note"},
]
assert actual == expected


opening_claim = {"text": "The entrance was open.", "source_ids": [30, 20]}

actual = get_sources_for_claim(opening_claim, sources)
expected = [
    {"id": 20, "title": "Photo of the open entrance"},
    {"id": 30, "title": "Observation note"},
]
assert actual == expected


announcement_claim = {"text": "The entrance was announced.", "source_ids": [10]}

actual = get_sources_for_claim(announcement_claim, sources)
expected = [
    {"id": 10, "title": "Entrance announcement"},
]
assert actual == expected


empty_id_claim = {"text": "The entrance was open.", "source_ids": []}

actual = get_sources_for_claim(empty_id_claim, sources)
expected = []
assert actual == expected



sources = [
    {
    "id": 20,
    "title": "Photo of the open entrance",
    "date": "2026-11-28",
    "type": "photograph",
    "verified": False
    }
]

empty_id_claim = {"text": "The entrance was open.", "source_ids": [20]}

actual = get_sources_for_claim(empty_id_claim, sources)
expected = [
    {
    "id": 20,
    "title": "Photo of the open entrance",
    "date": "2026-11-28",
    "type": "photograph",
    "verified": False
    }
]
assert actual == expected