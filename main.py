"""Write the houseplant's one-line review to /output/entry.txt."""

import os

# Candidates considered (plant voice, comic timing, originality, economy):
# 1. Watered on guilt, lit by accident, rotated never: I am not a
#    houseplant, I am his longest-running hostage negotiation.
# 2. He talks to me only when guests come, then calls my brown leaf
#    'autumnal' like I chose this.
# 3. Mostly drought, occasional flood, sincere apologies to a fern.
#    He means well; my roots have filed the paperwork anyway.
# 4. He waters me when the app reminds him, which is sweet: nothing
#    says love like outsourced remembering I am alive.
# Chosen: a star rating makes it a review, guilt/accident cover the
# watering and light, and 'autumnal' lands the neglect as the punchline.
ENTRY = (
    "Three stars: he waters me on guilt, lights me by accident, "
    "and calls my brown leaf 'autumnal' — as if I dressed for the drought."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
