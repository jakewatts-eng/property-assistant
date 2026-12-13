from assistant.parsing import parse_budget,parse_bedrooms, is_yes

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

def test_bedrooms_with_spaces():
    assert parse_bedrooms(" 3 ") == 3


def test_bedrooms_word_is_none():
    assert parse_bedrooms("two") is None


def test_bedrooms_empty_is_none():
    assert parse_bedrooms("") is None

def test_is_yes_plain():
    assert is_yes("yes") is True


def test_is_yes_messy():
    assert is_yes("  Yebo! ") is True


def test_is_yes_no():
    assert is_yes("no") is False


def test_is_yes_starts_with_y_but_means_no():
    assert is_yes("why do you need my number?") is False

def test_is_yes_please():
    assert is_yes("Yes please") is True


def test_is_yes_with_comma():
    assert is_yes("ok, thank you!") is True


def test_is_yes_but_question():
    assert is_yes("yes but why do you need my number") is False

def test_is_yes_empty():
    assert is_yes("") is False