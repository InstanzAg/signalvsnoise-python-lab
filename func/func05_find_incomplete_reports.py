

def find_incomplete_reports(reports):
    missing_information_id = []
    needed_information = [
        "category",
        "status",
        "affected_count"
    ]

    for report in reports:
        # cycles through the keys in 
        for key in needed_information:
            if key not in report:
                missing_information_id.append(report["id"])
                break
    # returns the id of a report with a missing information, that is explicitly needed
    return missing_information_id



if __name__ == "__main__":
    reports = [
        {"id": 1, "category": "accessibility", "status": "open", "affected_count": 4},
        {"id": 2, "category": "infrastructure", "status": "open", "affected_count": None},
        {"id": 3, "category": "accessibility", "status": "open"},
        {"id": 4, "affected_count": 2},
    ]

    print(find_incomplete_reports(reports))