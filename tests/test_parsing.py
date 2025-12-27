from bot.utils.parsing import parse_pick

def test_basic_pick_parsing():
    text = "NBA — Zion Williamson — Points — 19.5 — O — 1.78x"
    result = parse_pick(text)

    assert result is not None
    assert result["sport"] == "NBA"
    assert result["player"] == "Zion Williamson"
    assert result["prop_type"] == "Points"
    assert result["line"] == 19.5
    assert result["pick"] == "Over"
    assert result["odds"] == "1.78x"


def test_dash_instead_of_em_dash():
    text = "NBA - Zion Williamson - Points - 19.5 - U - -110"
    result = parse_pick(text)

    assert result is not None
    assert result["pick"] == "Under"
    assert result["odds"] == "-110"


def test_lowercase_pick():
    text = "NBA — Luka Doncic — Assists — 8.5 — over — 1.92x"
    result = parse_pick(text)

    assert result is not None
    assert result["pick"] == "Over"


def test_float_line_parsing():
    text = "NBA — LeBron James — Rebounds — 7.0 — O — 1.85x"
    result = parse_pick(text)

    assert result is not None
    assert isinstance(result["line"], float)
    assert result["line"] == 7.0


def test_invalid_format_returns_none():
    text = "this is not a pick"
    result = parse_pick(text)

    assert result is None


def test_missing_fields_returns_none():
    text = "NBA — Zion Williamson — Points — 19.5"
    result = parse_pick(text)

    assert result is None
