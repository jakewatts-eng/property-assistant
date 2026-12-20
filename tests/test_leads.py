import csv
from assistant.lead import save_lead


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.reader(file))


def test_new_file_gets_headings(tmp_path):
    path = tmp_path / "leads.csv"
    save_lead(path, "Thabo", "0821234567", "Hatfield", 2, 900000)
    rows = read_rows(path)
    assert rows[0] == ["name", "phone", "suburb", "bedrooms", "budget", "listing_id"]
    assert rows[1] == ["Thabo", "0821234567", "Hatfield", "2", "900000", ""]
    assert len(rows) == 2


def test_second_lead_is_added_not_overwritten(tmp_path):
    path = tmp_path / "leads.csv"
    save_lead(path, "Thabo", "0821234567", "Hatfield", 2, 900000)
    save_lead(path, "Anele", "0839876543", "Brooklyn", 3, 2000000)
    rows = read_rows(path)
    assert len(rows) == 3
    assert rows[2][0] == "Anele"