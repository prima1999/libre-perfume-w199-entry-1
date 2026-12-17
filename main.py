import os

LINES = [
    "Libre-Inspired Kitchen Perfume - one 10 g bottle (original blend, not the proprietary formula).",
    "Top: lavender oil 0.40 g, mandarin oil 0.30 g, blackcurrant bud absolute 0.10 g, petitgrain oil 0.15 g.",
    "Heart: lavender oil 0.35 g, orange blossom absolute 0.25 g, jasmine absolute 0.20 g.",
    "Base: synthetic musk 0.10 g, vanilla absolute 0.10 g, cedarwood oil 0.05 g, synthetic ambergris 0.05 g.",
    "Plus perfumer's alcohol 7.95 g.",
    "Weigh oils into a clean spray bottle on a 0.01 g scale, add alcohol, cap and swirl 1 minute - no heating needed.",
    "Macerate 14 days in a dark cupboard, shaking gently daily; label the date, rest 2 more days, then spray.",
    "Patch test: dab a little inside your elbow, wait 24 hours, and do not wear it if redness or itching appears.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
