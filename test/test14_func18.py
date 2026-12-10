from func.func18_find_missing_source_ids import find_missing_source_ids


sources = [
    {"id": 10, "title": "Entrance announcement"},
    {"id": 20, "title": "Photo of the open entrance"},
    {"id": 30, "title": "Observation note"},
]



claim = {
    "text": "The entrance was open.",
    "source_ids": [20, 30]
}

actual = find_missing_source_ids(claim, sources)
expected = []
assert actual == expected


claim = {
    "text": "The entrance was open.",
    "source_ids": [2 ,3 ,34 , 20, 99, 102]
}

actual = find_missing_source_ids(claim, sources)
expected = [2,3,34,99,102]
assert actual == expected


claim = {
    "text": "The entrance was open.",
    "source_ids": [70, 20, 99]
}

actual = find_missing_source_ids(claim, sources)
expected = [70, 99]
assert actual == expected


claim = {
    "text": "The entrance was open.",
    "source_ids": []
}

actual = find_missing_source_ids(claim, sources)
expected = []
assert actual == expected
