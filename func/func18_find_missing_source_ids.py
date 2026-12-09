

def find_missing_source_ids(claim, sources):
    # missing_source_ids = []
    # for source_id in claim["source_ids"]:
    #     for source in sources:
    #         if source_id == source["id"]:
    #             break
    #     else:
    #         missing_source_ids.append(source_id)
    # return missing_source_ids
    missing_source_ids = []
    available_source_ids = {source["id"] for source in sources}

    for source_id in claim["source_ids"]:
        if source_id not in available_source_ids:
            missing_source_ids.append(source_id)

    return missing_source_ids


if __name__ == "__main__":
    
    sources = [
        {"id": 10, "title": "Entrance announcement"},
        {"id": 20, "title": "Photo of the open entrance"},
        {"id": 30, "title": "Observation note"},
    ]
    
    claim = {
        "text": "The entrance was open.",
        "source_ids": [2 ,3 ,34 , 20, 99, 102]
    }
    
    print(find_missing_source_ids(claim, sources))