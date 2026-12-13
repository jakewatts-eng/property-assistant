from assistant.guard import find_prices, prices_are_valid

FAKE_MATCHES = [{"price_zar": "895000"}, {"price_zar": "1020000"}]

def test_find_prices():
    assert find_prices("Flats at R895,000 and R1,020,000") == [895000, 1020000]

def test_real_prices_pass():
    assert prices_are_valid("R895,000 or R1,020,000", FAKE_MATCHES, 1100000)

def test_made_up_price_fails():
    assert not prices_are_valid("Only R850,000!", FAKE_MATCHES, 1100000)

def test_budget_is_allowed():
    assert prices_are_valid("Within your R1,100,000 budget", FAKE_MATCHES, 1100000)

def test_second_price_made_up_fails():
    assert not prices_are_valid("R895,000 or R850,000", FAKE_MATCHES, 1100000)