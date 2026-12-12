from assistant.parsing import parse_budget

def test_plain_number():
    assert parse_budget("1200000") == 1200000

def test_comma_as_decimal_with_mil():
    assert parse_budget("1,2mil") == 1200000

def test_comma_as_decimal_with_m():
    assert parse_budget("R1,5m") == 1500000

def test_comma_as_decimal_with_k():
    assert parse_budget("950,5k") == 950500