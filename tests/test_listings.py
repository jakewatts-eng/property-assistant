from assistant.listings import features_of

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
