"""Write the funniest one-line excuse a battery could give for dying at 12%.

Design: draft several excuses in the battery's own smug voice, score each
for a concrete image, a fast turn, and a punchy final token, then write
only the winner. The gate allows 1-140 UTF-8 characters, one line.
"""

import os

CANDIDATES = [
    "I didn't die at 12%; I retired early after you opened 47 tabs and called it 'just checking one thing.'",
    "12% was my two weeks' notice. You spent it filming the sunset in 4K.",
    "You call it dying at 12%; I call it quitting before your ex texted back.",
    "I had 12% left, then you asked Maps, Camera, and God for directions simultaneously.",
    "That last 12% went to keeping your alarm alive. You're welcome. Goodnight forever.",
    "I died at 12% because the other 88% was spent pretending your screen brightness was normal.",
    "12% isn't empty - it's just enough to watch you panic and learn nothing.",
    "I had 12% left until you turned me into a flashlight, a hotspot, and a therapist.",
    "At 12% I filed for divorce. The charger gets custody of the good memories.",
    "My last 12% died holding the flashlight while you searched for the charger under me.",
]

CONCRETE = ("sunset", "flashlight", "charger", "tabs", "alarm", "hotspot")
TURNS = ("notice", "retired", "quitting", "divorce", "therapist", "forever")


def score(line):
    """Reward a concrete image and a turn; punish length past one breath."""
    points = 0
    lowered = line.lower()
    points += 3 * sum(word in lowered for word in CONCRETE)
    points += 3 * sum(word in lowered for word in TURNS)
    if "12%" in line:
        points += 4
    if len(line) <= 80:
        points += 3
    if len(line) > 110:
        points -= 4
    # Punchiness: the last token should do the work, ideally a hard
    # specific like "4K." rather than a soft trailing word.
    last = line.rstrip(".!?").rsplit(" ", 1)[-1]
    if any(ch.isdigit() for ch in last):
        points += 2
    if line.count(".") >= 2:
        points += 1  # setup, then turn: two beats, one breath
    return points


def choose():
    valid = [c for c in CANDIDATES if 1 <= len(c) <= 140 and c.strip()]
    return max(valid, key=score)


def main():
    line = choose()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
