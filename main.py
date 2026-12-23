import os

ENTRY = """Santal 33-inspired formula (10.00 g concentrate)
Top: cardamom oil 0.28 g; violet leaf absolute, 10% in DPG, 0.42 g.
Heart: orris butter (15% irones) 0.55 g; methyl ionone gamma 0.65 g; Hedione 0.80 g; cypriol (papyrus) oil 0.30 g.
Base: Javanol 1.90 g; Sandalore 1.10 g; Australian sandalwood 0.85 g; Iso E Super 1.45 g; ambroxan 0.55 g; Atlas cedarwood 0.65 g; Suederal LT leather 0.40 g; birch tar, 10% in DPG, 0.10 g.
Dilution: 20% parfum — 2.00 g concentrate into 8.00 g perfumer's alcohol (scale: 10.00 g into 40.00 g).
Method: weigh base, then heart, then top, into a tared vial on a 0.01 g scale; warm in a water bath only until ambroxan and orris dissolve, never boil. Cap and macerate 14 days in the dark, shaking daily; chill overnight, paper-filter, rest 7 days, bottle.
Patch test: spray the inner elbow once, wait 24–48 hours; wear only if no redness or itch. Never wear concentrate neat; keep off eyes and broken skin, away from flame. If irritation starts, wash with soap and stop."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
