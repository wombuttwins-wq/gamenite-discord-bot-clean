import json
from unittest.mock import patch
from bot.sheets import write_to_sheet

def test_write_to_sheet_sends_correct_payload():
    sample_pick = {
        "date": "2025-12-27",
        "capper": "Ben",
        "sport": "NBA",
        "player": "Zion Williamson",
        "prop_type": "Points",
        "line": 19.5,
        "pick": "Over",
        "odds": "1.78x"
    }

    with patch("bot.sheets.requests.post") as mock_post:
        write_to_sheet(sample_pick)

        # Ensure POST was called exactly once
        mock_post.assert_called_once()

        # Extract the call arguments
        args, kwargs = mock_post.call_args

        # Check that JSON payload matches
        assert "json" in kwargs
        assert kwargs["json"] == sample_pick
