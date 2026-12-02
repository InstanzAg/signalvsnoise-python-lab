from func.func10_ensure_unique_ids import ensure_unique_ids
from func.func13_load_reports import load_reports
from func.func14_save_reports import save_reports


def add_report(path, new_report):
    reports = load_reports(path)
    reports.append(new_report)
    ensure_unique_ids(reports)
    save_reports(reports, path)

        

if __name__ == "__main__":
    add_report("sample_data/reports.json", {"id": 3, "category": "accessibility", "status": "open", "affected_count": 3})