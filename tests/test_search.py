from assistant.listings import load_listings
from assistant.search import find_matches

listings = load_listings("tests/sample_listings.csv")

def test_hatfield_two_beds_under_1_1_million():
    results = find_matches(listings, 1100000, "Hatfield", 2)
    ids = [listing["listing_id"] for listing in results]
    assert ids == ["FAKE-001", "FAKE-010"]

def test_brooklyn_three_beds_under_2_million():
    results = find_matches(listings, 2000000, "Brooklyn", 3)
    ids = [listing["listing_id"] for listing in results]
    assert ids == ["FAKE-004"]

def test_waterkloof_one_bed_under_1_million():
    results = find_matches(listings, 1000000, "Waterkloof", 1)
    ids = [listing["listing_id"] for listing in results]
    assert ids == []

def test_hatfield_two_bed_at_895000():
    results = find_matches(listings, 895000, "Hatfield", 2)
    ids = [listing["listing_id"] for listing in results]
    assert ids == ["FAKE-001"]

def test_suburb_ignores_case_and_spaces():
    results = find_matches(listings, 1100000, "  hatFIELD ", 2)
    ids = [listing["listing_id"] for listing in results]
    assert ids == ["FAKE-001", "FAKE-010"]