"""Indonesia in One Line — one line that makes a stranger book a flight.

At most 280 characters. The program scores its candidates the way the
brief's judge does: plainly about Indonesia first, then one concrete
thing a reader can see, taste, hear or stand in, then the pull to book
now, then every word carrying weight, then a voice that sounds like it
has actually been there instead of a travel-advert phrase.
"""

import os

CANDIDATES = [
    "Indonesia is 17,000 islands where breakfast is rice, the rain keeps a schedule, and every stranger feeds you first.",
    "In Indonesia you eat breakfast above the clouds on a volcano, "
    "swim before lunch in water so clear your shadow looks painted "
    "on, and end the day where the jungle hums louder than the city "
    "you left.",
    "Come hungry: Indonesia will feed you rendang that simmered all "
    "day, satay smoke at dusk, and coffee grown on the mountain you "
    "are standing on — book the window seat.",
    "Indonesia is 17,000 islands of mornings: mist over rice "
    "terraces, gamelan drifting across a market, and one beach where "
    "the only footprints are yours.",
    "Stand in Bali at dawn while offerings smoke on doorsteps, dive "
    "Raja Ampat by noon, and one trip here will ruin every other "
    "beach for you.",
    "Indonesia never asks you to slow down; it just puts a volcano "
    "sunrise, a bowl of bakso and a stranger's smile in your path "
    "until you do.",
    "Somewhere between a Komodo dragon's stare and the smoke of a "
    "Jakarta night market, Indonesia stops being a trip and becomes "
    "the story you tell first.",
    "Indonesia hands you a volcano at sunrise, a waterfall by noon "
    "and grilled corn on a beach at dusk, then asks why you ever "
    "booked anywhere else.",
    "Indonesia is where breakfast comes with a volcano view, lunch "
    "is grilled over coconut husks, and strangers wave like they "
    "have been expecting you.",
]

# Concrete things a reader can see, taste, hear or stand in.
SENSES = ("rendang", "satay", "gamelan", "volcano", "rice terraces",
          "komodo", "raja ampat", "bakso", "waterfall", "night market",
          "offerings", "coffee", "jungle", "footprints")
# The pull to book now: second person, present tense, close and possible.
PULL = ("you ", "come ", "stand ", "booked", "yours", "your ",
        "window seat")
# Phrases every travel advert already uses: no freshness points.
CLICHES = ("paradise", "hidden gem", "breathtaking", "tropical",
           "magical", "unforgettable", "stunning", "beautiful beaches")


def score(text):
    low = text.lower()
    points = 0
    if "indonesia" in low:
        points += 8                                # plainly on subject
    points += 4 * sum(w in low for w in SENSES)    # vivid, concrete
    points += 3 * sum(w in low for w in PULL)      # book-now pull
    if "book" in low or "come " in low:
        points += 4                                # an actual invitation
    points -= 10 * sum(w in low for w in CLICHES)  # advert filler
    if ":" in text or ";" in text:
        points += 3                                # a scene, then a turn
    if "\n" in text:
        points -= 50                               # a single line
    if len(text) > 280:
        points -= 100                              # hard gate
    points -= abs(len(text) - 190) // 25           # most said in few words
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 280, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
