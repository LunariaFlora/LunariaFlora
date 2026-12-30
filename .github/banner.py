"""Select the profile banner in Pacific time, including daylight saving time."""
from datetime import datetime
from pathlib import Path
import re
from zoneinfo import ZoneInfo

PACIFIC = ZoneInfo("America/Los_Angeles")
ASSETS = "https://raw.githubusercontent.com/LunariaFlora/LunariaFlora/main/assets/hanami/"
BANNER = re.compile(r"(?m)^(!\[[^\n]*\]\(" + re.escape(ASSETS) + r")(?:blue|violet)(\.svg\))$")


def theme(instant):
    if instant.tzinfo is None:
        raise ValueError("Expected an aware datetime")
    hour = instant.astimezone(PACIFIC).hour
    return "violet" if 7 <= hour < 22 else "blue"


def update(markdown, instant):
    name = theme(instant)
    result, count = BANNER.subn(rf"\g<1>{name}\g<2>", markdown)
    if count != 1:
        raise ValueError("Expected exactly one seaside banner in README.md")
    return result


if __name__ == "__main__":
    now = datetime.now(PACIFIC)
    print(f"{now.isoformat()} -> {theme(now)}")
    path = Path("README.md")
    old = path.read_text(encoding="utf-8")
    new = update(old, now)
    if new != old:
        path.write_text(new, encoding="utf-8")
