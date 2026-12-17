from assistant.extract import parse_details

def test_budget_is_parsed():
    result = parse_details('{"budget": "R1,4mil", "suburb": "Parkhurst", "bedrooms": 2}')
    assert result["budget"] == 1400000

def test_missing_budget_gives_none():
    result = parse_details('{"suburb": "Parkhurst", "bedrooms": 2}')
    assert result["budget"] is None

def test_not_json_gives_none():
    assert parse_details("Sorry, I can't help") is None

def test_suburb_is_parsed():
    result = parse_details('{"budget": "R1,4mil", "suburb": "Parkhurst", "bedrooms": 2}')
    assert result["suburb"] == "Parkhurst"

def test_missing_suburb_gives_none():
    result = parse_details('{"budget": "R1,4mil", "bedrooms": 2}')
    assert result["suburb"] is None

def test_bedrooms_is_parsed():
    result = parse_details('{"budget": "R1,4mil", "suburb": "Parkhurst", "bedrooms": 2}')
    assert result["bedrooms"] == 2

def test_missing_bedrooms_gives_none():
    result = parse_details('{"budget": "R1,4mil", "suburb": "Parkhurst"}')
    assert result["bedrooms"] is None

def test_pets_is_parsed():
    result = parse_details('{"budget": "R1,4mil", "suburb": "Parkhurst", "bedrooms": 2, "pets": true}')
    assert result["pets"] is True

def test_no_pets_is_parsed():
    result = parse_details('{"budget": "R1,4mil", "suburb": "Parkhurst", "bedrooms": 2, "pets": false}')
    assert result["pets"] is False

def test_no_pets_entered_is_parsed():
    result = parse_details('{"budget": "R1,4mil", "suburb": "Parkhurst", "bedrooms": 2}')
    assert result["pets"] is False