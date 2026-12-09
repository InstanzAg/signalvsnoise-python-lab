
def get_sources_for_claim(claim, sources):
    matching_sources = []
    if sources:
        for source in sources:
            if source["id"] in claim["source_ids"]:
                matching_sources.append({"id": source["id"], "title": source["title"]})
    return matching_sources

if __name__ == "__main__":
    sources = [
        {"id": 10, "title": "Entrance announcement"},
        {"id": 20, "title": "Photo of the open entrance"},
        {"id": 30, "title": "Observation note"},
    ]

    announcement_claim = {"text": "The entrance was announced.", "source_ids": [10]}
    opening_claim = {"text": "The entrance was open.", "source_ids": [20, 30]}


    actual = get_sources_for_claim(opening_claim, sources)
    expected = [
        {"id": 20, "title": "Photo of the open entrance"},
        {"id": 30, "title": "Observation note"},
    ]
    assert actual == expected