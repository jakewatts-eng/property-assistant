from assistant.parsing import parse_budget

def test_plain_number():
    assert parse_budget("1200000") == 1200000

def test_rand_with_thousands_commas():
    assert parse_budget("R1,200,000") == 1200000

def test_spaces_between_thousands():
    assert parse_budget("1 200 000") == 1200000

def test_rand_with_m():
    assert parse_budget("R1.2m") == 1200000

def test_million_word():
    assert parse_budget("1.2 million") == 1200000

def test_mil():
    assert parse_budget("1.2 mil") == 1200000

def test_k():
    assert parse_budget("950k") == 950000

def test_decimal_rounding():
    assert parse_budget("R4.1m") == 4100000

def test_not_a_number_returns_none():
    assert parse_budget("not sure") is None

def test_comma_as_decimal_with_mil():
    assert parse_budget("1,2mil") == 1200000

def test_comma_as_decimal_with_m():
    assert parse_budget("R1,5m") == 1500000

def test_comma_as_decimal_with_k():
    assert parse_budget("950,5k") == 950500