from assistant.choice import choose_listing

two_listings = [{"listing_id" : "FAKE-001", "suburb" : "Braamfontein"},
                {"listing_id" : "FAKE-003", "suburb" : "Braamfontein"}]

def test_plain_number_returns_that_listing():
    assert choose_listing("2",two_listings) == two_listings[1]

def test_out_of_range_number_returns_none():
    assert choose_listing("7", two_listings) is None

def test_listing_id_returns_that_listing():
    assert choose_listing("FAKE-003", two_listings) == two_listings[1]

def test_listing_id_in_the_wrong_case_still_returns_it():
    assert choose_listing("fake-003", two_listings) == two_listings[1]

def test_listing_id_with_spaces_around_it_still_returns_it():
    assert choose_listing("  FAKE-001  ", two_listings) == two_listings[0]

def test_unknown_listing_id_returns_none():
    assert choose_listing("FAKE-999", two_listings) is None

def test_ordinal_word_in_a_sentence_returns_that_listing():
    assert choose_listing("the second one", two_listings) == two_listings[1]

def test_ordinal_word_past_the_end_returns_none():
    assert choose_listing("third", two_listings) is None

def test_nonsense_text_returns_none():
    assert choose_listing("maybe later", two_listings) is None