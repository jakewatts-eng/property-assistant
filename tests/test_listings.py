import pytest
from assistant.listings import features_of, validate_listings

def test_features_split_on_semicolon():
    listing = {"features": "Solar geyser; Fibre ready; Borehole"}
    assert features_of(listing) == ["Solar geyser", "Fibre ready", "Borehole"]


def test_features_strip_uneven_spacing():
    listing = {"features": "Solar geyser; Fibre ready ;Borehole"}
    assert features_of(listing) == ["Solar geyser", "Fibre ready", "Borehole"]


def test_features_single_feature():
    listing = {"features": "Pet friendly"}
    assert features_of(listing) == ["Pet friendly"]


def test_features_empty_cell_gives_empty_list():
    listing = {"features": ""}
    assert features_of(listing) == []


def test_features_keeps_original_case():
    listing = {"features": "North-facing balcony; Fibre ready"}
    assert features_of(listing) == ["North-facing balcony", "Fibre ready"]

def good_listing():
    return {
        "listing_id": "FAKE-JHB-001",
        "status": "available",
        "suburb": "Braamfontein",
        "price_zar": "549000",
        "bedrooms": "1",
        "pet_friendly": "no",
        "description": "A flat",
        "features": "Fibre ready",
    }


def test_valid_listing_does_not_raise():
    validate_listings([good_listing()])


def test_bad_price_raises():
    listing = good_listing()
    listing["price_zar"] = "1 200 000"
    with pytest.raises(ValueError):
        validate_listings([listing])


def test_bad_bedrooms_raises():
    listing = good_listing()
    listing["bedrooms"] = "two"
    with pytest.raises(ValueError):
        validate_listings([listing])


def test_unrecognised_status_raises():
    listing = good_listing()
    listing["status"] = "avaliable"
    with pytest.raises(ValueError):
        validate_listings([listing])


def test_bad_pet_friendly_raises():
    listing = good_listing()
    listing["pet_friendly"] = "maybe"
    with pytest.raises(ValueError):
        validate_listings([listing])


def test_missing_column_raises():
    listing = good_listing()
    del listing["suburb"]
    with pytest.raises(ValueError):
        validate_listings([listing])