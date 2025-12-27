import re

def parse_pick(text):
    # Split on — or - with spaces
    parts = re.split(r"\s*[—-]\s*", text)

    # Expecting: sport, player, prop, line, pick, odds
    if len(parts) < 6:
        return None

    sport = parts[0]
    player = parts[1]
    prop_type = parts[2]
    line = parts[3]

    raw_pick = parts[4].lower()
    if raw_pick in ["o", "over"]:
        pick = "Over"
    elif raw_pick in ["u", "under"]:
        pick = "Under"
    else:
        pick = parts[4]

    odds = parts[5]

    return {
        "sport": sport,
        "player": player,
        "prop_type": prop_type,
        "line": float(line),
        "pick": pick,
        "odds": odds
    }
