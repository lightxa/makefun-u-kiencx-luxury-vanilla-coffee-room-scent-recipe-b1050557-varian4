"""Vanilla Espresso Wax Melts: a short room scent recipe entry."""

ENTRY = (
    "Vanilla Espresso Wax Melts\n"
    "Makes 8 melts. Melt 100 g beeswax pellets with 20 g coconut oil in a "
    "heatproof jug set in simmering water, stirring to 70C; never heat wax "
    "directly. Remove from heat and cool to 60C. Stir in 10 g finely ground "
    "espresso, 2 g vanilla bean powder, 3 g cocoa powder and 0.5 g ground "
    "cardamom for 1 minute, so coffee stays rich but vanilla softens it. "
    "Pour into a silicone ice-cube tray, cool 2 hours, then cure covered "
    "for 48 hours. Warm one melt in an electric wax warmer for up to "
    "3 hours, never unattended; room scent only, not for skin or food. "
    "Scent: dark espresso and cocoa first, then creamy vanilla with a "
    "whisper of cardamom, like a quiet luxury cafe.\n"
)


import os


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
