from bot.utils.normalize import normalize_odds

def test_decimal_odds_strip_x():
    assert normalize_odds("1.78x") == 1.78

def test_decimal_odds_plain():
    assert normalize_odds("1.92") == 1.92

def test_american_odds_negative():
    assert normalize_odds("-110") == 1.91

def test_american_odds_positive():
    assert normalize_odds("+150") == 2.50
